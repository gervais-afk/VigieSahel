import os
import resend
from dotenv import load_dotenv
from typing import List

# Charger les variables d'environnement
load_dotenv()

# Configuration Resend
resend.api_key = os.environ.get("RESEND_API_KEY")

def format_alert_email(nom: str, ville: str, niveau_alerte: str, message_detail: str) -> str:
    """Génère le corps de l'email en HTML."""
    return f"""
    <div style="font-family: Arial, sans-serif; max-width: 600px; margin: 0 auto; padding: 20px; border: 1px solid #e1e4e8; border-radius: 10px;">
        <h2 style="color: #E53935; text-align: center;">🚨 VigieSahel : Alerte Qualité de l'Air</h2>
        <p>Bonjour <strong>{nom}</strong>,</p>
        <p>Vous recevez cet email car vous êtes abonné(e) aux alertes environnementales pour la ville de <strong>{ville}</strong>.</p>
        
        <div style="background-color: #FFEBEE; padding: 15px; border-left: 5px solid #E53935; margin: 20px 0;">
            <h3 style="margin-top: 0; color: #C62828;">Niveau : {niveau_alerte}</h3>
            <p style="margin-bottom: 0;">{message_detail}</p>
        </div>
        
        <p>Restez en sécurité et consultez l'application pour plus de détails en temps réel.</p>
        <hr style="border: none; border-top: 1px solid #eee; margin: 20px 0;">
        <p style="font-size: 12px; color: #888; text-align: center;">Ceci est un message automatique de l'équipe VigieSahel.</p>
    </div>
    """

def send_alert_email(email_to: str, nom: str, ville: str, niveau_alerte: str, message_detail: str) -> bool:
    """Envoie un email via l'API Resend."""
    if not resend.api_key:
        print("Erreur: Clé API Resend manquante.")
        return False
        
    try:
        html_content = format_alert_email(nom, ville, niveau_alerte, message_detail)
        params = {
            "from": "VigieSahel <onboarding@resend.dev>",
            "to": [email_to],
            "subject": f"📍 Alerte {ville} - {niveau_alerte}",
            "html": html_content,
        }
        resend.Emails.send(params)
        return True
    except Exception as e:
        print(f"Erreur lors de l'envoi de l'email à {email_to} : {e}")
        return False

def get_subscribers_for_city(supabase_client, ville: str) -> List[dict]:
    """Récupère les abonnés actifs pour une ville donnée."""
    if not supabase_client:
        return []
    try:
        res = supabase_client.table("abonnements_alertes").select("*").eq("ville", ville).eq("actif", True).execute()
        return res.data if res.data else []
    except Exception as e:
        print(f"Erreur DB : {e}")
        return []

def trigger_alerts_for_city(supabase_client, ville: str, pm25_val: float):
    """Logique principale pour déclencher les alertes."""
    # Déterminer le niveau d'alerte
    if pm25_val > 55:
        niveau = "Alerte Rouge 🔴"
        message = "Risque très élevé d'Infection Respiratoire Aiguë (IRA). Le port du masque est fortement recommandé aujourd'hui."
    elif pm25_val > 35:
        niveau = "Qualité Dégradée 🟠"
        message = "La qualité de l'air est moyenne. Vigilance préconisée pour les populations sensibles."
    else:
        # On n'envoie pas d'alerte si tout va bien, ou on l'envoie pour test ?
        # Pour la démo, on peut envoyer un message rassurant, mais en vrai on ne spamme pas.
        niveau = "Test Qualité Air 🟢"
        message = "Ceci est un test : La qualité de l'air est bonne, aucune précaution particulière."
        
    subscribers = get_subscribers_for_city(supabase_client, ville)
    print(f"Envoi de l'alerte '{niveau}' à {len(subscribers)} abonnés de {ville}.")
    
    success_count = 0
    for sub in subscribers:
        email = sub.get("email_ou_tel")
        nom = sub.get("nom")
        if email and "@" in email:
            if send_alert_email(email, nom, ville, niveau, message):
                success_count += 1
                
    return success_count
