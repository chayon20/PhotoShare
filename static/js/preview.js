document.querySelector('input[type="file"]').addEventListener('change', function(e){
    const preview = document.getElementById('preview');
    preview.innerHTML = '';
    for(let i=0; i<this.files.length; i++){
        const reader = new FileReader();
        reader.onload = function(event){
            const img = document.createElement('img');
            img.src = event.target.result;
            img.width = 100;
            preview.appendChild(img);
        }
        reader.readAsDataURL(this.files[i]);
    }
});
