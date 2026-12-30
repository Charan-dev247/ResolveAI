import { useState } from "react"

import type {
    Priority,
    TicketCreate
} from "../types/ticket"


interface TicketFormProps {
    onCreate: (ticket: TicketCreate) => Promise<void>
    disabled: boolean
}


function TicketForm({ onCreate, disabled }: TicketFormProps) {

    const [title, setTitle] = useState("")
    const [description, setDescription] = useState("")
    const [priority, setPriority] = useState<Priority>("medium")
    const [error, setError] = useState("")


    async function handleSubmit(
        event: React.FormEvent<HTMLFormElement>
    ) {

        event.preventDefault()
        setError("")

        if (disabled) {
            return
        }

        if (
            title.trim().length < 5 ||
            description.trim().length < 10
        ) {
            setError("Please enter valid ticket details.")
            return
        }

        try {

            await onCreate({
                title: title.trim(),
                description: description.trim(),
                priority
            })

            setTitle("")
            setDescription("")
            setPriority("medium")

        } catch (error) {

            setError(
                error instanceof Error
                    ? error.message
                    : "Unable to create ticket."
            )
        }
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
                    disabled={disabled}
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
                    disabled={disabled}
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
                    disabled={disabled}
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

            {error && (
                <p
                    role="alert"
                    className="text-sm text-red-600"
                >
                    {error}
                </p>
            )}

            <button
                type="submit"
                disabled={disabled}
                className="w-full rounded-lg bg-indigo-600 p-3 font-medium text-white hover:bg-indigo-700 disabled:cursor-not-allowed disabled:opacity-50"
            >
                {disabled ? "Please wait..." : "Submit Ticket"}
            </button>

        </form>
    )
}

export default TicketForm