// Add learning resource library foundation
// Standalone StudyNest feature foundation.

export const featureName = "learning-resource-library";
export const requiredFields = ["title","resourceType","resourceUrl","subjectId"];

export function validateRecord(input) {
  const errors = [];

  if (!input || typeof input !== "object" || Array.isArray(input)) {
    return { valid: false, errors: ["Input must be an object."] };
  }

  for (const field of requiredFields) {
    const value = input[field];

    if (value === undefined || value === null || String(value).trim() === "") {
      errors.push(field + " is required.");
    }
  }

  return { valid: errors.length === 0, errors };
}

export function createRecord(input, options = {}) {
  const validation = validateRecord(input);

  if (!validation.valid) {
    return { success: false, errors: validation.errors };
  }

  const timestamp = options.createdAt || new Date().toISOString();

  return {
    success: true,
    record: {
      ...input,
      id: options.id || null,
      createdAt: timestamp,
      updatedAt: timestamp
    }
  };
}
