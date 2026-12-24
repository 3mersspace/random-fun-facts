// Change this if your FastAPI backend runs on another address or port.
const FACT_ENDPOINT = "http://127.0.0.1:8000/fact";

const factElement = document.getElementById("fact");

async function loadFact() {
  try {
    const response = await fetch(FACT_ENDPOINT);
    if (!response.ok) throw new Error(`Request failed: ${response.status}`);

    const data = await response.json();
    if (typeof data.fact !== "string" || !data.fact.trim()) {
      throw new Error("The response did not include a fact.");
    }

    factElement.textContent = data.fact;
  } catch (error) {
    factElement.textContent = "Couldn't load a fun fact.";
    console.error("Could not load the fact:", error);
  }
}

loadFact();
