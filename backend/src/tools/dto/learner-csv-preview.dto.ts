import { IsString, MaxLength, MinLength } from "class-validator";
export class LearnerCsvPreviewDto {
  @IsString() @MinLength(1) @MaxLength(5_000_000)
  csvText!: string;
}
