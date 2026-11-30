import { validate } from "class-validator";
import { LearnerCsvPreviewDto } from "./dto/learner-csv-preview.dto";

describe("LearnerCsvPreviewDto", () => {
  it("accepts bounded CSV text", async () => {
    const dto = Object.assign(new LearnerCsvPreviewDto(), { csvText: "studentId,name\nS1,Sam" });
    expect(await validate(dto)).toHaveLength(0);
  });
  it("rejects empty CSV text", async () => {
    const dto = Object.assign(new LearnerCsvPreviewDto(), { csvText: "" });
    expect((await validate(dto)).length).toBeGreaterThan(0);
  });
});
