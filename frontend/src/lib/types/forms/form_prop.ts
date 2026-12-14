import type { ValidationErrors } from "../errors/validation_errors";

export interface FormProp {
    success?: boolean,
    message?: string,
    problem?: ValidationErrors
}