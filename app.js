document.addEventListener("DOMContentLoaded", () => {
    const dropArea = document.getElementById("drop-area");
    const fileInput = document.getElementById("fileElem");
    const jobDescInput = document.getElementById("jobDescription");
    const submitBtn = document.getElementById("submitBtn");
    const status = document.getElementById("status");
  
    let uploadedFile = null;
  
    // Drag & drop handling
    dropArea.addEventListener("dragover", (e) => {
      e.preventDefault();
      dropArea.classList.add("highlight");
    });
  
    dropArea.addEventListener("dragleave", () => {
      dropArea.classList.remove("highlight");
    });
  
    dropArea.addEventListener("drop", (e) => {
      e.preventDefault();
      dropArea.classList.remove("highlight");
      uploadedFile = e.dataTransfer.files[0];
      dropArea.querySelector("p").textContent = `Uploaded: ${uploadedFile.name}`;
    });
  
    fileInput.addEventListener("change", () => {
      uploadedFile = fileInput.files[0];
      dropArea.querySelector("p").textContent = `Uploaded: ${uploadedFile.name}`;
    });
  
    // Submit form
    submitBtn.addEventListener("click", async () => {
      if (!uploadedFile || !jobDescInput.value.trim()) {
        status.textContent = "❌ Please upload a resume and enter a job description.";
        return;
      }
  
      status.textContent = "⏳ Optimizing your resume...";
  
      const formData = new FormData();
      formData.append("resume", uploadedFile);
      formData.append("jobDescription", jobDescInput.value);
  
      try {
        const response = await fetch("http://127.0.0.1:5001/optimize", {
          method: "POST",
          body: formData,
        });
  
        if (!response.ok) {
          throw new Error("Server error");
        }
  
        // Get optimized file as blob and download it
        const blob = await response.blob();
        const url = window.URL.createObjectURL(blob);
        const a = document.createElement("a");
        a.href = url;
        a.download = `optimized_${uploadedFile.name}`;
        document.body.appendChild(a);
        a.click();
        a.remove();
        status.textContent = "✅ Resume optimized and downloaded!";
      } catch (err) {
        console.error(err);
        status.textContent = "❌ Error: Failed to fetch. Check backend logs.";
      }
    });
  });
  