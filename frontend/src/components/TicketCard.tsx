
import { useState } from "react"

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

    onAssign: (
        id: number,
        assignedToId: number | null
    ) => void

    disabled: boolean
}


function TicketCard({
    ticket,
    onStatusChange,
    onDelete,
    onAssign,
    disabled
}: TicketCardProps) {

    const [assigneeId, setAssigneeId] = useState("")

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

            {/* Ticket ownership details */}

            <div className="mt-4 space-y-2 rounded-lg bg-slate-50 p-3 text-sm text-slate-600">

                <p>
                    Organization: #{ticket.organization_id}
                </p>

                <p>
                    Created by: User #{ticket.created_by_id}
                </p>

                <p>
                    Assigned to:{" "}
                    {ticket.assigned_to_id !== null
                        ? `User #${ticket.assigned_to_id}`
                        : "Unassigned"}
                </p>

            </div>

            {/* Ticket assignment controls */}

            <form
                className="mt-4 flex flex-wrap items-center gap-2"

                onSubmit={event => {
                    event.preventDefault()

                    const userId = Number(assigneeId)

                    if (
                        Number.isSafeInteger(userId) &&
                        userId > 0
                    ) {
                        onAssign(ticket.id, userId)
                    }
                }}
            >

                <input
                    type="number"
                    min={1}
                    step={1}
                    required
                    aria-label="Assignee user ID"
                    placeholder="Agent user ID"
                    value={assigneeId}
                    disabled={disabled}
                    onChange={event =>
                        setAssigneeId(event.target.value)
                    }
                    className="w-36 rounded-lg border border-slate-300 p-2 text-sm"
                />

                <button
                    type="submit"
                    disabled={disabled || !assigneeId}
                    className="rounded-lg bg-blue-600 px-4 py-2 text-sm font-medium text-white hover:bg-blue-700 disabled:opacity-50"
                >
                    Assign
                </button>

                <button
                    type="button"
                    disabled={
                        disabled ||
                        ticket.assigned_to_id === null
                    }
                    onClick={() =>
                        onAssign(ticket.id, null)
                    }
                    className="rounded-lg bg-slate-100 px-4 py-2 text-sm font-medium text-slate-700 hover:bg-slate-200 disabled:opacity-50"
                >
                    Unassign
                </button>

            </form>

            {/* Status and delete controls */}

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
