$(document).ready(function () {
    const form = $("#formLogin");
    const username = $("#username");
    const password = $("#password");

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

        return isValid;
    }

    form.on("submit", function (e) {
        if (!validate()) {
            e.preventDefault();
        }
    });

    // Remove error on typing
    username.on("input", function () {
        clearError(username);
    });

    password.on("input", function () {
        clearError(password);
    });
});
