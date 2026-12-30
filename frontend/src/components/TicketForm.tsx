import { useState } from "react"

import type {
    Priority,
    TicketCreate
} from "../types/ticket"


interface TicketFormProps {
    onCreate: (ticket: TicketCreate) => void
}


function TicketForm({ onCreate }: TicketFormProps) {

    const [title, setTitle] = useState("")
    const [description, setDescription] = useState("")
    const [priority, setPriority] = useState<Priority>("medium")


    function handleSubmit(
        event: React.FormEvent<HTMLFormElement>
    ) {

        event.preventDefault()

        if (
            title.trim().length < 5 ||
            description.trim().length < 10
        ) {
            return
        }

        onCreate({
            title: title.trim(),
            description: description.trim(),
            priority
        })

        setTitle("")
        setDescription("")
        setPriority("medium")
    }


    return (
        <form
            onSubmit={handleSubmit}
            className="space-y-4 rounded-xl border border-slate-200 bg-white p-6"
        >

            <h2 className="text-xl font-semibold text-slate-900">
                Create Ticket
            </h2>

            <div>
                <label
                    htmlFor="title"
                    className="mb-1 block text-sm font-medium"
                >
                    Title
                </label>

                <input
                    id="title"
                    type="text"
                    value={title}
                    onChange={event => setTitle(event.target.value)}
                    minLength={5}
                    maxLength={100}
                    required
                    placeholder="Enter ticket title"
                    className="w-full rounded-lg border border-slate-300 p-3"
                />
            </div>

            <div>
                <label
                    htmlFor="description"
                    className="mb-1 block text-sm font-medium"
                >
                    Description
                </label>

                <textarea
                    id="description"
                    value={description}
                    onChange={event => setDescription(event.target.value)}
                    minLength={10}
                    maxLength={2000}
                    required
                    rows={4}
                    placeholder="Describe your issue"
                    className="w-full rounded-lg border border-slate-300 p-3"
                />
            </div>

            <div>
                <label
                    htmlFor="priority"
                    className="mb-1 block text-sm font-medium"
                >
                    Priority
                </label>

                <select
                    id="priority"
                    value={priority}
                    onChange={event =>
                        setPriority(event.target.value as Priority)
                    }
                    className="w-full rounded-lg border border-slate-300 p-3"
                >
                    <option value="low">Low</option>
                    <option value="medium">Medium</option>
                    <option value="high">High</option>
                </select>
            </div>

            <button
                type="submit"
                className="w-full rounded-lg bg-indigo-600 p-3 font-medium text-white hover:bg-indigo-700"
            >
                Submit Ticket
            </button>

        </form>
    )
}

export default TicketForm