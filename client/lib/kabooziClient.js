// Optional integration with a KabOozi host (e.g. AiGeekHub's Creative
// Command Center) when this app is embedded in an iframe. Purely additive —
// standalone use of MicroDrama AI is completely unaffected whether or not a
// host is present.
//
// MicroDrama AI runs entirely on a single self-hosted MuAPI key with no
// internal credit/billing system of its own — there is no per-user BYOK
// provider key here for a host to receive, so this only implements the
// usage-reporting half of the KabOozi protocol (v1.1).
//
// The cost figure itself is a BEST-EFFORT ESTIMATE, not a MuAPI-verified
// price — see server/utils/cost_tracker.py for exactly what is and isn't
// covered (video generation only; image/LLM agent calls aren't priced at
// all, so this under-counts real spend for a run).
//
// Host protocol: https://github.com/aigeekhub/creative-command-center/blob/main/docs/KABOOZI-API-CONFIG.md
const isEmbedded = typeof window !== "undefined" && window.self !== window.top;

// providerId 'external-usd' is the convention for modules (like this one)
// that have their own backend billing rather than calling a host-registered
// provider directly: `units` is the cost in US cents, which the host
// converts to credits at its own configured rate.
export function reportGenerationUsage(costUsd) {
  if (!isEmbedded) return;
  const cost = Number(costUsd);
  if (!Number.isFinite(cost) || cost <= 0) return;

  window.parent.postMessage(
    {
      type: "kaboozi:usage",
      version: 1,
      providerId: "external-usd",
      action: "generate-drama",
      units: Math.round(cost * 100),
    },
    "*"
  );
}

// Optional: listen for the host's credit-status reply. No UI is wired to
// this yet — it's exposed as a DOM event so a future UI surface can consume
// it without touching this integration layer again.
if (isEmbedded && typeof window !== "undefined") {
  window.addEventListener("message", (event) => {
    if (event.data?.type === "kaboozi:credit-status" && event.data?.version === 1) {
      window.dispatchEvent(
        new CustomEvent("kaboozi:credit-status-updated", {
          detail: { balance: event.data.balance, low: event.data.low },
        })
      );
    }
  });
}
