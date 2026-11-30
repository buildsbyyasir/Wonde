import { runDomainTool } from "./tools.logic";

describe("Wonde business logic", () => {
  it("returns a valid result for the demo input", () => {
    const result = runDomainTool("attendance_rate", {enrolledLearners:100,presentToday:80,absentToday:20,riskThresholdPct:85});
    expect(result).toBeDefined();
  });

  it("rejects invalid input", () => {
    expect(runDomainTool("attendance_rate",{enrolledLearners:100,presentToday:90,absentToday:20,riskThresholdPct:85})).toThrow();
  });

  it("rejects unknown tool keys", () => {
    expect(() => runDomainTool("unknown_tool", {})).toThrow("Unknown tool.");
  });
});
