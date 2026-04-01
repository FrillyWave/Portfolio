const modal = document.getElementById("modal");
const modalTitle = document.getElementById("modal-title");
const modalDesc = document.getElementById("modal-desc");
const modalStack = document.getElementById("modal-stack")
const closeBtn = document.getElementById("close");



document.querySelectorAll(".project").forEach((project) => {
    project.addEventListener("click", () => {
        console.log("Click détecté")
        
        const index = project.dataset.index;
        modal.style.display = "flex";
        modalTitle.textContent = projects[index].title;
        modalDesc.textContent = projects[index].desc;
        modalStack.innerHTML = projects[index].stack.map(item => `<p>${item}</p>`).join("")

    });
});


closeBtn.onclick = () => modal.style.display = "none";
window.onclick = (e) => { if(e.target == modal) modal.style.display = "none"; }