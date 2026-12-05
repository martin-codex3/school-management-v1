import type { AcademicTermResponse } from "../academic_terms/academic_term_response";

export interface AcademicYearTermResponse {
    id: string,
    name: string,
    start_date: string,
    end_date: string,
    enrollment_starts_at: string,
    enrollment_ends_at: string,
    description: string,
    status: string,
    created_date: string,
    updated_date: string,
    academic_terms: AcademicTermResponse[]
}