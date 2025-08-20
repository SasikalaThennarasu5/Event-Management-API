const API_URL = "/api/events";

document.addEventListener("DOMContentLoaded", () => {
  const eventTableBody = document.querySelector("#eventTable tbody");
  const eventForm = document.querySelector("#eventForm");

  // Load events
  async function loadEvents() {
    const res = await fetch(API_URL);
    const events = await res.json();
    eventTableBody.innerHTML = "";
    events.forEach(event => {
      const row = document.createElement("tr");
      row.innerHTML = `
        <td>${event.id}</td>
        <td>${event.name}</td>
        <td>${event.date}</td>
        <td>${event.location}</td>
        <td class="text-end">
          <button class="btn btn-sm btn-danger" onclick="deleteEvent(${event.id})">Delete</button>
        </td>
      `;
      eventTableBody.appendChild(row);
    });
  }

  // Add event
  eventForm.addEventListener("submit", async (e) => {
    e.preventDefault();
    const name = document.querySelector("#name").value;
    const date = document.querySelector("#date").value;
    const location = document.querySelector("#location").value;
    await fetch(API_URL, {
      method: "POST",
      headers: {"Content-Type": "application/json"},
      body: JSON.stringify({ name, date, location })
    });
    eventForm.reset();
    loadEvents();
  });

  // Delete event
  window.deleteEvent = async (id) => {
    await fetch(`${API_URL}/${id}`, { method: "DELETE" });
    loadEvents();
  };

  loadEvents();
});
