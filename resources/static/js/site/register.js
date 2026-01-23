$(document).ready(function () {
    const form = $("#formRegister");
    const fullname = $("#fullname");
    const username = $("#username");
    const password = $("#password");
    const confirmation = $("#confirmation");

    function showError(input, message) {
        input.addClass("is-invalid");
        if (!input.next(".invalid-feedback").length) {
            input.after(`<div class="invalid-feedback">${message}</div>`);
        } else {
            input.next(".invalid-feedback").text(message);
        }
    }

    function clearError(input) {
        input.removeClass("is-invalid");
        input.next(".invalid-feedback").remove();
    }

    function validate() {
        let isValid = true;

        // Validate fullname
        if (fullname.val().trim() === "") {
            showError(fullname, "Required full name");
            isValid = false;
        } else {
            clearError(fullname);
        }

        // Validate username
        if (username.val().trim() === "") {
            showError(username, "Required username");
            isValid = false;
        } else {
            clearError(username);
        }

        // Validate password
        if (password.val().trim() === "") {
            showError(password, "Required password");
            isValid = false;
        } else {
            clearError(password);
        }

        // Validate confirmation
        if (confirmation.val().trim() === "") {
            showError(confirmation, "Required confirmation");
            isValid = false;
        } else if (confirmation.val().trim() !== password.val().trim()) {
            showError(confirmation, "Confirmation must match Password");
            isValid = false;
        } else {
            clearError(confirmation);
        }

        return isValid;
    }

    form.on("submit", function (e) {
        if (!validate()) {
            e.preventDefault();
        }
    });

    // Bind username
    username.on("blur", async function (e) {
        let u = username.val().trim();
        if (u.length == 0) {
            return false;
        }
        let response = await fetch('/check-username?username=' + u);
        if (!response.ok) {
            console.error("Server response error");
            return false;
        }
        let exists = await response.json();
        if (exists) {
            showError(username, "User already registered");
        } else {
            clearError(username);
        }
    });

    // Bind confirmation
    confirmation.on("blur", function (e) {
        if (!validate()) {
            e.preventDefault();
        }
    });

    // Remove error on typing
    fullname.on("input", function () {
        clearError(fullname);
    });

    username.on("input", function () {
        clearError(username);
    });

    password.on("input", function () {
        clearError(password);
    });

    confirmation.on("input", function () {
        clearError(confirmation);
    });
});
