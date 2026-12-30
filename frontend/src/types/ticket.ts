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
}