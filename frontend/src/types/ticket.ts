export type Priority = "low" | "medium" | "high"

export type TicketStatus =
    | "open"
    | "in_progress"
    | "resolved"

export interface TicketCreate {
    title: string
    description: string
    priority: Priority
}

export interface Ticket extends TicketCreate {
    id: number
    status: TicketStatus
    organization_id: number
    created_by_id: number
    assigned_to_id: number | null
}

export interface TicketAssign {
    assigned_to_id: number | null
}