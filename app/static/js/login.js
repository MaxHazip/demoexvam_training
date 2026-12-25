"use strict"

const form = document.querySelector("#login-form");

form.addEventListener("submit", async (event) => {

    event.preventDefault();

    const errorFields = document.querySelectorAll(".error-field")

    errorFields.forEach((field) => {

        field.textContent = "";

    });

    const formData = new FormData(form);

    const data = Object.fromEntries(formData);

    const response = await fetch(
        "/users/auth",
        {
            "method": "POST",
            "headers": {
                "Content-Type": "application/json"
            },
            "body": JSON.stringify(data)
        }
    );

    let errorField = document.querySelector("#form-message")

    if (!response.ok) {

        const error = await response.json();

        if (Object.hasOwn(error, "detail")) {

            for (const fieldError of error.detail) {

                const field = fieldError.loc[1];

                if (field !== null && field !== undefined) {

                    errorField = document.querySelector(`#${field}-error`);

                    console.log(errorField)

                    if (errorField === null || errorField === undefined) {

                        errorField = document.querySelector(`#form-message`);

                    }

                    errorField.textContent = fieldError.msg;

                } else {

                    errorField.textContent = fieldError.msg;

                }

            }

        } else {

            errorField.textContent = error["message"];

        }

        return;
        

    }

    window.location.href = "/dashboard"

});