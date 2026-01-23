$(document).ready(function () {
    // Forms
    const formProfile = $("#formProfile");
    const formPassword = $("#formPassword");
    const formPreferences = $("#formPreferences");

    // Personal Information
    const fullname = $("#fullname");
    const username = $("#username");
    const email = $("#email");

    // Change Password
    const currentPassword = $('#current_password');
    const newPassword = $('#new_password');
    const confirmNewPassword = $('#confirm_new_password');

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

    // Function to see if email is valid
    function isValidEmail(testEmail) {
        const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return regex.test(testEmail);
    }

    // Profile Form
    function validateProfile() {
        let isValid = true;

        clearError(fullname);
        clearError(username);
        clearError(email);

        if (fullname.val().trim() === "") {
            showError(fullname, "Required full name");
            isValid = false;
        } else {
            clearError(fullname);
        }

        if (username.val().trim() === "") {
            showError(username, "Required username");
            isValid = false;
        } else {
            clearError(username);
        }

        if (email.val().trim() === "") {
            showError(email, "Required email");
            isValid = false;
        } else if (!isValidEmail(email.val().trim())) {
            showError(email, "Please, enter a valid email")
            isValid = false;
        } else {
            clearError(email);
        }

        return isValid;
    }

    // Handler submit form
    formProfile.on("submit", function (e) {
        if (!validateProfile()) {
            e.preventDefault();
            return false;
        }
    });

    // Remove error on typing
    fullname.on("input", function () {
        clearError(fullname);
    });
    username.on("input", function () {
        clearError(username);
    });
    email.on("input", function () {
        clearError(email);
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
    // Bind email
    email.on("blur", function (e) {
        let testEmail = email.val().trim();
        if (testEmail.length == 0) {
            return false;
        }
        if (!isValidEmail(testEmail)) {
            showError(email, "Please, enter a valid email");
        } else {
            clearError(email);
        }
    });


    // Validation Password
    function validatePasswordChange() {
        let isValid = true;

        clearError(currentPassword);
        clearError(newPassword);
        clearError(confirmNewPassword);

        if (currentPassword.val().trim() === "") {
            showError(currentPassword, "Required current password");
            isValid = false;
        } else {
            clearError(currentPassword);
        }

        if (newPassword.val().trim() === "") {
            showError(newPassword, "Required new password");
            isValid = false;
        } else {
            clearError(newPassword);
        }

        if (confirmNewPassword.val().trim() === "") {
            showError(confirmNewPassword, "Required confirmation");
            isValid = false;
        } else if (confirmNewPassword.val().trim() !== newPassword.val().trim()) {
            showError(confirmNewPassword, "Confirmation must match New Password");
            isValid = false;
        } else {
            clearError(confirmNewPassword);
        }

        return isValid;
    }

    // Handler submit form
    formPassword.on("submit", function (e) {
        if (!validatePasswordChange()) {
            e.preventDefault();
            return false;
        }
    });

    // Remove error on typing
    currentPassword.on("input", function () {
        clearError(currentPassword);
    });
    newPassword.on("input", function () {
        clearError(newPassword);
    });
    // Bind email
    confirmNewPassword.on("blur", function (e) {
        if (confirmNewPassword.val().trim() !== newPassword.val().trim()) {
            showError(confirmNewPassword, "Confirmation must match New Password");
        } else {
            clearError(confirmNewPassword);
        }
    });

    $('#confirmDelete').on('click', function() {
        $('#formDeleteAccount').submit();
    });
});

function confirmDelete() {
    $('#deleteConfirmationModal').modal('show')
}
