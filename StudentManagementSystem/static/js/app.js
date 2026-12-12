document.addEventListener("DOMContentLoaded", function () {
    const autoAlerts = document.querySelectorAll(".alert[data-auto-dismiss='true']");
    autoAlerts.forEach(function (alertEl) {
        setTimeout(function () {
            if (typeof bootstrap !== "undefined" && bootstrap.Alert) {
                const instance = bootstrap.Alert.getOrCreateInstance(alertEl);
                instance.close();
            } else {
                alertEl.remove();
            }
        }, 4500);
    });
});