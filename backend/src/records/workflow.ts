export const transitions: Record<string, string> = {
  "activate": "active",
  "place_on_leave": "on_leave",
  "graduate": "graduated",
  "withdraw": "withdrawn"
};
export function resolveAction(action: string): string {
  const next = transitions[action];
  if (!next) throw new Error(`Unsupported workflow action: ${action}`);
  return next;
}
