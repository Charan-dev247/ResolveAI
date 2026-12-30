import { useState } from "react"

import Header from "./components/Header"
import TicketCard from "./components/TicketCard"
import TicketForm from "./components/TicketForm"

import type {
    Ticket,
    TicketCreate
} from "./types/ticket"


function App() {

    const [tickets, setTickets] = useState<Ticket[]>([
        {
            id: 1,
            title: "Unable to reset password",
            description: "Password reset email is not being received.",
            priority: "high",
            status: "open"
        },
        {
            id: 2,
            title: "Payment failed",
            description: "Payment was deducted but the order was not placed.",
            priority: "medium",
            status: "in_progress"
        }
    ])


    function handleCreateTicket(ticketData: TicketCreate) {

        setTickets(previousTickets => {

            const nextId =
                Math.max(0, ...previousTickets.map(ticket => ticket.id)) + 1

            const newTicket: Ticket = {
                id: nextId,
                ...ticketData,
                status: "open"
            }

            return [...previousTickets, newTicket]
        })
    }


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
                        <TicketForm onCreate={handleCreateTicket} />
                    </div>

                    <section className="lg:col-span-2">

                        <h2 className="mb-4 text-xl font-semibold">
                            All Tickets
                        </h2>

                        {tickets.length === 0 ? (
                            <p className="text-slate-500">
                                No tickets available.
                            </p>
                        ) : (
                            <div className="grid gap-4">
                                {tickets.map(ticket => (
                                    <TicketCard
                                        key={ticket.id}
                                        ticket={ticket}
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