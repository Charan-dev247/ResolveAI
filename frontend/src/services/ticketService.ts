import type {
    Ticket,
    TicketCreate,
    TicketStatus,
    TicketAssign
} from "../types/ticket"


const BASE_URL = import.meta.env.VITE_API_BASE_URL
const TICKET_URL = `${BASE_URL}/api/v1/tickets`


async function request(
    path: string = "",
    options?: RequestInit
): Promise<Response> {

    const response = await fetch(
        `${TICKET_URL}${path}`,
        options
    )

    if (!response.ok) {
        throw new Error(
            `API request failed: ${response.status}`
        )
    }

    return response
}


export async function getTickets(
    signal?: AbortSignal
): Promise<Ticket[]> {

    const response = await request("", { signal })

    return response.json()
}


export async function createTicket(
    ticketData: TicketCreate
): Promise<Ticket> {

    const response = await request("", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(ticketData)
    })

    return response.json()
}


export async function updateTicketStatus(
    ticketId: number,
    status: TicketStatus
): Promise<Ticket> {

    const response = await request(`/${ticketId}`, {
        method: "PATCH",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ status })
    })

    return response.json()
}


export async function deleteTicket(
    ticketId: number
): Promise<void> {

    await request(`/${ticketId}`, {
        method: "DELETE"
    })
}

export async function assignTicket(
    ticketId: number,
    assignment: TicketAssign
): Promise<Ticket> {

    const response = await request(`/${ticketId}/assign`, {
        method: "PATCH",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(assignment)
    })

    return response.json()
}