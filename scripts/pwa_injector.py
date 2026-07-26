import streamlit as st

def inject_pwa_manifest():
    """
    Injecte un manifest.json dynamique dans le document HTML de Streamlit.
    Celui-ci permet au navigateur (Chrome/Safari) de reconnaître l'application
    comme une PWA (Progressive Web App) et de l'installer sur téléphone.
    """
    manifest_script = """
    <script>
    // Éviter de l'injecter plusieurs fois si la page se recharge
    if (!window.parent.document.getElementById("pwa-manifest")) {
        const manifest = {
            "name": "VigieSahel",
            "short_name": "VigieSahel",
            "description": "Système d'Alerte Sanitaire et Agricole pour la région du Sahel",
            "start_url": "./",
            "display": "standalone",
            "background_color": "#F9F9F9",
            "theme_color": "#43A047",
            "icons": [
                {
                    "src": "https://img.icons8.com/color/512/globe-earth.png",
                    "sizes": "192x192",
                    "type": "image/png"
                },
                {
                    "src": "https://img.icons8.com/color/512/globe-earth.png",
                    "sizes": "512x512",
                    "type": "image/png"
                }
            ]
        };
        const stringManifest = JSON.stringify(manifest);
        const blob = new Blob([stringManifest], {type: 'application/manifest+json'});
        const manifestURL = URL.createObjectURL(blob);
        
        const link = window.parent.document.createElement('link');
        link.id = "pwa-manifest";
        link.rel = 'manifest';
        link.href = manifestURL;
        window.parent.document.head.appendChild(link);
        
        // Notification dans la console pour vérifier que ça a marché
        console.log("PWA Manifest injecté avec succès !");
    }
    </script>
    """
    
    # On utilise st.components.v1 pour injecter le JS de manière fiable et invisible (hauteur=0)
    st.components.v1.html(manifest_script, height=0, width=0)
