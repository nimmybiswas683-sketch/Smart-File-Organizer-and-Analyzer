document.addEventListener('DOMContentLoaded', function() {
    const uploadForm = document.getElementById('uploadForm') || document.querySelector('form[action*="upload"]');
    const fileInput = document.getElementById('fileInput') || document.querySelector('input[type="file"]');
    
    if (uploadForm) {
        uploadForm.addEventListener('submit', function(e) {
            e.preventDefault(); 
            
            const formData = new FormData();
            if (!fileInput || fileInput.files.length === 0) {
                alert("Please select at least one file first!");
                return;
            }
            
            formData.append('file', fileInput.files[0]);
            
            fetch('/upload_files', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'transaction_complete') {
                    alert("🎉 Success: " + data.message);
                } else {
                    alert("⚠️ Error: " + data.message);
                }
            })
            .catch(err => {
                console.error(err);
                alert("Something went wrong during the upload process.");
            });
        });
    }

    const optimizerBtn = document.querySelector('button.btn-success') || document.getElementById('runOptimizer');
    if (optimizerBtn) {
        optimizerBtn.addEventListener('click', function(e) {
            e.preventDefault();
            
            fetch('/analyze', {
                method: 'POST'
            })
            .then(response => response.json())
            .then(data => {
                if (data.status === 'pipeline_success') {
                    alert("🚀 System Clean Up Successful!");
                } else {
                    alert("⚠️ Optimization Process Encountered issues.");
                }
            })
            .catch(err => {
                console.error(err);
                alert("Could not connect to cleaning pipeline.");
            });
        });
    }
});