function updateImage(input) {
    const editor = input.closest(".image-editor");
    if (!editor || !input.files[0]) return;
    if (input.dataset.previewUrl) URL.revokeObjectURL(input.dataset.previewUrl);
    const url = URL.createObjectURL(input.files[0]);
    input.dataset.previewUrl = url;
    const image = document.createElement("img");
    image.src = url;
    image.alt = "Tanlangan rasm";
    image.className = "image-preview";
    editor.querySelector(".image-frame").replaceChildren(image);
}

document.addEventListener("change", event => {
    if (event.target.matches('input[type="file"]')) updateImage(event.target);
});
