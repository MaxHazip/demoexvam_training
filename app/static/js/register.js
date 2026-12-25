"use strict";

const form = document.querySelector("#register-form");

form.addEventListener("submit", async (event) => {

    event.preventDefault();

    const errorsFields = document.querySelectorAll(".error-field")

    errorsFields.forEach((errorField) => {

        errorField.textContent = "";
        
    });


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

    let errorField = document.querySelector(`#form-message`);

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

    errorField.textContent = "Регистрация успешна";

    form.reset();

});