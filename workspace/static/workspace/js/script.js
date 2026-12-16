/* =====================================
   WORKSPHERE — INTERACTIVE FEATURES
   ===================================== */

document.addEventListener("DOMContentLoaded", function () {

    // 1. Delete confirmation
    const deleteForms = document.querySelectorAll(".delete-form");

    deleteForms.forEach(function (form) {
        form.addEventListener("submit", function (event) {
            const confirmed = confirm(
                "Are you sure you want to delete this task?"
            );

            if (!confirmed) {
                event.preventDefault();
            }
        });
    });

    // 2. Mobile sidebar toggle
    const menuButton = document.getElementById("menu-toggle");
    const sidebar = document.querySelector(".sidebar");

    if (menuButton && sidebar) {
        menuButton.addEventListener("click", function () {
            sidebar.classList.toggle("sidebar-open");
        });
    }

    // 3. Automatically hide success/error messages
    const messages = document.querySelectorAll(".message");

    messages.forEach(function (message) {
        setTimeout(function () {
            message.classList.add("message-hidden");
        }, 4000);
    });

    // 4. Search tasks by title
    const searchInput = document.getElementById("task-search");
    const taskItems = document.querySelectorAll(".task-item");

    if (searchInput) {
        searchInput.addEventListener("input", function () {
            const searchText = searchInput.value.toLowerCase();

            taskItems.forEach(function (task) {
                const title = task.querySelector("h3");

                if (title) {
                    const matches = title.textContent
                        .toLowerCase()
                        .includes(searchText);

                    task.style.display = matches ? "flex" : "none";
                }
            });
        });
    }

});