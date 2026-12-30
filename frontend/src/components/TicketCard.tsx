import type { Ticket } from "../types/ticket"

interface TicketCardProps {
    ticket: Ticket
}

function TicketCard({ ticket }: TicketCardProps) {

    const priorityColors = {
        low: "bg-green-100 text-green-700",
        medium: "bg-amber-100 text-amber-700",
        high: "bg-red-100 text-red-700"
    }

    const statusLabels = {
        open: "Open",
        in_progress: "In Progress",
        resolved: "Resolved"
    }

    return (
        <article className="rounded-xl border border-slate-200 bg-white p-5">

            <div className="mb-3 flex items-center justify-between gap-2">

                <span className="text-sm text-slate-500">
                    Ticket #{ticket.id}
                </span>

                <span className={`rounded-full px-3 py-1 text-xs font-medium
                    ${priorityColors[ticket.priority]}`}>
                    {ticket.priority}
                </span>

            </div>

            <h2 className="text-lg font-semibold text-slate-900">
                {ticket.title}
            </h2>

            <p className="mt-2 break-words text-sm text-slate-600">
                {ticket.description}
            </p>

            <div className="mt-4 border-t border-slate-100 pt-3">
                <span className="text-sm font-medium text-indigo-600">
                    {statusLabels[ticket.status]}
                </span>
            </div>

        </article>
    )
}

export default TicketCard