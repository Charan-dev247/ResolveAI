
import { useEffect, useState } from "react"

import Header from "./components/Header"
import TicketCard from "./components/TicketCard"
import TicketForm from "./components/TicketForm"

import type {
    Ticket,
    TicketCreate,
    TicketStatus
} from "./types/ticket"

import {
    getTickets,
    createTicket,
    updateTicketStatus,
    deleteTicket,
    assignTicket
} from "./services/ticketService"


function App() {

    const [tickets, setTickets] = useState<Ticket[]>([])
    const [loading, setLoading] = useState(true)
    const [busy, setBusy] = useState(false)
    const [error, setError] = useState("")
    const [loadFailed, setLoadFailed] = useState(false)


    // Retrieve tickets when the dashboard loads

    useEffect(() => {

        const controller = new AbortController()

        async function loadTickets() {

            try {

                const data = await getTickets(
                    controller.signal
                )

                if (!controller.signal.aborted) {
                    setTickets(data)
                }

            } catch {

                if (!controller.signal.aborted) {
                    setError("Unable to connect to the backend.")
                    setLoadFailed(true)
                }

            } finally {

                if (!controller.signal.aborted) {
                    setLoading(false)
                }
            }
        }

        loadTickets()

        return () => controller.abort()

    }, [])


    // Create a new ticket

    async function handleCreateTicket(
        ticketData: TicketCreate
    ) {

        setBusy(true)
        setError("")

        try {

            const newTicket = await createTicket(ticketData)

            setTickets(previousTickets => [
                ...previousTickets,
                newTicket
            ])

        } finally {

            setBusy(false)
        }
    }


    // Update ticket status

    async function handleStatusChange(
        ticketId: number,
        status: TicketStatus
    ) {

        setBusy(true)
        setError("")

        try {

            const updatedTicket = await updateTicketStatus(
                ticketId,
                status
            )

            setTickets(previousTickets =>
                previousTickets.map(ticket =>
                    ticket.id === ticketId
                        ? updatedTicket
                        : ticket
                )
            )

        } catch {

            setError("Unable to update ticket status.")

        } finally {

            setBusy(false)
        }
    }


    // Delete a ticket

    async function handleDeleteTicket(
        ticketId: number
    ) {

        const confirmed = window.confirm(
            "Are you sure you want to delete this ticket?"
        )

        if (!confirmed) {
            return
        }

        setBusy(true)
        setError("")

        try {

            await deleteTicket(ticketId)

            setTickets(previousTickets =>
                previousTickets.filter(
                    ticket => ticket.id !== ticketId
                )
            )

        } catch {

            setError("Unable to delete ticket.")

        } finally {

            setBusy(false)
        }
    }


    // Assign or unassign a ticket

    async function handleAssign(
        ticketId: number,
        assignedToId: number | null
    ) {

        setBusy(true)
        setError("")

        try {

            const updatedTicket = await assignTicket(
                ticketId,
                {
                    assigned_to_id: assignedToId
                }
            )

            setTickets(previousTickets =>
                previousTickets.map(ticket =>
                    ticket.id === ticketId
                        ? updatedTicket
                        : ticket
                )
            )

        } catch (err) {

            setError(
                err instanceof Error
                    ? err.message
                    : "Unable to update ticket assignment."
            )

        } finally {

            setBusy(false)
        }
    }


    // Calculate dashboard statistics

    const openTickets = tickets.filter(
        ticket => ticket.status === "open"
    ).length

    const resolvedTickets = tickets.filter(
        ticket => ticket.status === "resolved"
    ).length


    return (
        <div className="min-h-screen bg-slate-100">

            <Header />

            <main className="mx-auto max-w-7xl p-6">

                <h1 className="mb-6 text-3xl font-bold text-slate-900">
                    Ticket Dashboard
                </h1>

                {error && (
                    <div
                        role="alert"
                        className="mb-6 rounded-lg bg-red-100 p-4 text-red-700"
                    >
                        {error}
                    </div>
                )}

                <div className="mb-8 grid gap-4 sm:grid-cols-3">

                    <div className="rounded-xl border border-slate-200 bg-white p-5">
                        <p className="text-sm text-slate-500">
                            Total Tickets
                        </p>

                        <p className="mt-2 text-3xl font-bold">
                            {tickets.length}
                        </p>
                    </div>

                    <div className="rounded-xl border border-slate-200 bg-white p-5">
                        <p className="text-sm text-slate-500">
                            Open Tickets
                        </p>

                        <p className="mt-2 text-3xl font-bold text-indigo-600">
                            {openTickets}
                        </p>
                    </div>

                    <div className="rounded-xl border border-slate-200 bg-white p-5">
                        <p className="text-sm text-slate-500">
                            Resolved Tickets
                        </p>

                        <p className="mt-2 text-3xl font-bold text-green-600">
                            {resolvedTickets}
                        </p>
                    </div>

                </div>


                <div className="grid items-start gap-6 lg:grid-cols-3">

                    <div>
                        <TicketForm
                            onCreate={handleCreateTicket}
                            disabled={loading || busy || loadFailed}
                        />
                    </div>

                    <section className="lg:col-span-2">

                        <h2 className="mb-4 text-xl font-semibold">
                            All Tickets
                        </h2>

                        {loading ? (

                            <p className="text-slate-500">
                                Loading tickets...
                            </p>

                        ) : loadFailed ? (

                            <p className="text-red-600">
                                Start the backend and refresh this page.
                            </p>

                        ) : tickets.length === 0 ? (

                            <p className="text-slate-500">
                                No tickets available.
                            </p>

                        ) : (

                            <div className="grid gap-4">

                                {tickets.map(ticket => (
                                    <TicketCard
                                        key={ticket.id}
                                        ticket={ticket}
                                        onStatusChange={handleStatusChange}
                                        onDelete={handleDeleteTicket}
                                        onAssign={handleAssign}
                                        disabled={busy}
                                    />
                                ))}

                            </div>

                        )}

                    </section>

                </div>

            </main>

        </div>
    )
}

export default App
