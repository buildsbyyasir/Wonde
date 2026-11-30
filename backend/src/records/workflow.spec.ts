import { resolveAction } from "./workflow";
describe("workflow actions", () => {
  it("maps valid actions to a status", () => { expect(resolveAction(Object.keys({"activate": "active", "place_on_leave": "on_leave", "graduate": "graduated", "withdraw": "withdrawn"})[0])).toBe(Object.values({"activate": "active", "place_on_leave": "on_leave", "graduate": "graduated", "withdraw": "withdrawn"})[0]); });
  it("rejects unsupported actions", () => { expect(() => resolveAction("not-a-real-action")).toThrow("Unsupported workflow action"); });
});
