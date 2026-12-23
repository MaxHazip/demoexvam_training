"use strict";

const form = document.querySelector("#register-form");

form.addEventListener("submit", async (event) => {

    event.preventDefault();

    const formData = new FormData(form);

    const data = Object.fromEntries(formData);

    const response = await fetch(
        "/users/register", 
        {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(data)
        }
    );

    if (!response.ok) {

        const error = await response.json();

        if (Object.hasOwn(error, "detail")) {

            for (const fieldError of error.detail) {

                const field = fieldError.loc[1];

                const errorField = document.querySelector(`#${field}-error`);

                errorField.textContent = fieldError.msg;

            }

        } else {

            const errorField = document.querySelector(`#form-error`);

            errorField.textContent = error["message"];

        }
        
        return;

    }

    form.reset();

});