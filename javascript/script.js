// Affiche les posts YouTube (données dans posts.js, mises à jour automatiquement)
function afficherPosts() {
    var conteneur = document.getElementById("posts");

    if (typeof POSTS === "undefined" || POSTS.length === 0) {
        conteneur.innerHTML =
        "<p class='msg_posts'>Aucun post pour le moment. " +
        "<a href='https://www.youtube.com/@guffie_79.2/posts' target='_blank'>Voir sur YouTube</a></p>";
        return;
    }

    for (var i = 0; i < POSTS.length; i++) {
        var p = POSTS[i];
        var bloc = document.createElement("div");
        bloc.className = "post";

        // En-tête : avatar + nom + date
        var entete = document.createElement("div");
        entete.className = "post_entete";
        entete.innerHTML =
        "<div class='post_avatar'>G</div>" +
        "<div><p class='post_nom'>Guffie_79.2</p><p class='post_date'></p></div>";
        entete.querySelector(".post_date").textContent = p.date || "";
        bloc.appendChild(entete);

        // Texte
        if (p.texte) {
            var texte = document.createElement("p");
            texte.className = "post_texte";
            texte.textContent = p.texte;
            bloc.appendChild(texte);
        }

        // Image (cliquable vers le post sur YouTube)
        if (p.image) {
            var lien = document.createElement("a");
            lien.href = p.url;
            lien.target = "_blank";
            var img = document.createElement("img");
            img.className = "post_image";
            img.src = p.image;
            img.alt = "Image du post";
            lien.appendChild(img);
            bloc.appendChild(lien);
        }

        // Pied : j'aime + lien
        var pied = document.createElement("p");
        pied.className = "post_pied";
        pied.textContent = (p.likes ? p.likes + " j'aime  -  " : "");
        var voir = document.createElement("a");
        voir.href = p.url;
        voir.target = "_blank";
        voir.textContent = "Voir sur YouTube";
        pied.appendChild(voir);
        bloc.appendChild(pied);

        conteneur.appendChild(bloc);
    }
}
