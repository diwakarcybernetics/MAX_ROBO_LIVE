fetch("/api/projects")
  .then(res => res.json())
  .then(data => {
    const container = document.getElementById("projects");
    if (!container) return;

    container.innerHTML = "";

    data.forEach((p, i) => {
      const card = document.createElement("div");
      card.className = "card";
      card.style.animation = "fadeInUp 0.6s ease forwards";
      card.style.animationDelay = `${i * 0.1}s`;

      card.innerHTML = `
        <img src="${p.image}" alt="${p.title}" class="project-img">
        <h3>${p.title}</h3>
        <p>${p.tech}</p>
        <b>₹${p.price}</b><br><br>
        <a class="btn" href="/project/${p.id}">View</a>
      `;

      container.appendChild(card);
    });
  });