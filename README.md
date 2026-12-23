# ielts-writing-grader
Prepare to be fde engineer

# IELTS Writing Task 2 Grader

Grades IELTS Task 2 essays with the Claude API and returns
structured band scores as JSON.

## What works so far
- JSON scores through tool use, validated in Python
- Prompt caching for the grading rubric (2,463 tokens read from cache)
- Streaming responses

## Test results
| Sample essay | Band |
|---|---|
| Low | 5.0 |
| Mid | 7.0 |
| High | 8.0 |

## How to run
1. Open a notebook in Google Colab
2. Add `ANTHROPIC_API_KEY` to Colab Secrets
3. Run the cells from top to bottom

## Next
Batch API, cost logging, error handling, MCP server (Spring Boot)
