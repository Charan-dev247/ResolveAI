import type {
    Ticket,
    TicketStatus
} from "../types/ticket"


interface TicketCardProps {
    ticket: Ticket
    onStatusChange: (
        id: number,
        status: TicketStatus
    ) => void
    onDelete: (id: number) => void
    disabled: boolean
}


function TicketCard({
    ticket,
    onStatusChange,
    onDelete,
    disabled
}: TicketCardProps) {

    const priorityColors = {
        low: "bg-green-100 text-green-700",
        medium: "bg-amber-100 text-amber-700",
        high: "bg-red-100 text-red-700"
    }

    return (
        <article className="rounded-xl border border-slate-200 bg-white p-5">

            <div className="mb-3 flex items-center justify-between">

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

            <div className="mt-4 flex flex-wrap items-center justify-between gap-3 border-t border-slate-100 pt-3">

                <select
                    aria-label={`Status of ticket ${ticket.id}`}
                    value={ticket.status}
                    disabled={disabled}
                    onChange={event =>
                        onStatusChange(
                            ticket.id,
                            event.target.value as TicketStatus
                        )
                    }
                    className="rounded-lg border border-slate-300 p-2 text-sm"
                >
                    <option value="open">
                        Open
                    </option>

                    <option value="in_progress">
                        In Progress
                    </option>

                    <option value="resolved">
                        Resolved
                    </option>
                </select>

                <button
                    type="button"
                    disabled={disabled}
                    onClick={() => onDelete(ticket.id)}
                    className="rounded-lg bg-red-50 px-4 py-2 text-sm font-medium text-red-600 hover:bg-red-100 disabled:opacity-50"
                >
                    Delete
                </button>

            </div>

        </article>
    )
}

export default TicketCard