import type { ValidationErrors } from "../errors/validation_errors";

export interface FormProp {
    success?: boolean,
    problem?: ValidationErrors
}