This repo contains a logical model of the global AI ecosystem. The model is defined by a schema using LinkML written in YAML, with a model instance also written in YAML.

The model instance includes values for variables (such as canonical orders of magnitude of elements in the global economy) and is used to generate mermaid diagrams embedded in a Markdown document representing different perspectives from the model (e.g. Governance, Economic, Technical, and whole of model). 

The build process generates web pages using Docusaurus.

### Purpose

The model was created to make sense of how the global AI ecosystem works so that better understanding is developed of how things work, why they work that way, and the consequences of decisions and individual, organisation, and government levels.

The schema is defined in the `ai_ecosystem_schema.yaml` file.

The model instance is defined in the `ai_ecosystem.yaml` file.

The sense-making / insight deriving purpose of this model is its core value proposition. 

### Use

We want to be able to ask powerful questions of the model and have the explanation be derived from the model - ASSUMING THAT THE MODEL CAN CORRECTLY AND ADEQUATELY answer the question. It is entirely possible that questions may surface gaps or errors in the model. In which case the model will need to be improved through updates to the model itself.

An example of the kind of question we want the model to help answer and understand is:

"The current global interests in AI include the to-be-expected discussions on existential threats and employment threats from AI. Other than these,  a significant volume of discussion is on the utility and economic impact of "AI Agents". **Where can a viewer see AI Agents in our model?**"

### Contributing Inquiries & Sense-Making Pages

For a reproducible model-level jurisdiction check, run:

```sh
python scripts/analyze_ecosystem.py projection --jurisdiction apac --from N_REGULATOR --to N_FRONTIER_LAB --json
```

The `projection` query accepts `eu`, `us`, `china`, `uk`, or `apac`, with optional
`--from` and `--to` node filters. It reports matching edges as `included`,
`excluded`, or `ambiguous`, with their scope basis and endpoint scope.
Unscoped edges follow the schema's common-endpoint rule. `global` endpoints
span the selected regime; `multi_jurisdictional` endpoints alone do not
identify which regimes they span. An explicit edge scope can resolve that
ambiguity for the edge, but an endpoint explicitly outside the selected scope excludes it.
An empty edge scope or `multi_jurisdictional` edge scope is ambiguous unless
an endpoint excludes it. Results describe model scope, not observed operation.
`apac` spans several countries: a result is a model
projection, not evidence of Australian legal applicability. Standing inquiries
retain their whole-model behavior.

To explore a new question or generate an inquiry page:
1. Open your LLM environment of choice (e.g., Google AI Studio, Claude, ChatGPT etc.).
2. Load the system instructions from [`prompts/inquiry_protocol.md`](./prompts/inquiry_protocol.md).
3. Provide the canonical model [`model/ai_ecosystem.yaml`](./model/ai_ecosystem.yaml) as context
4. Explore your question conversationally, "how does the model ... ?"
5. If the analysis (response) is sound, then 
   1. prompt the AI: *"Draft the inquiry artifact."* 
   2. Save the output to `docs/inquiries/<inquiry-id>.md` and submit a Pull Request.
6. If the analysis shows that there is a gap, then flag an update request as an issue. 

**WARNING:** Be careful with step 3, some AI prompt dialogues struggle with attached YAML files and get caught in a loop (Google Gemini can do this at times). If in doubt, paste/post the content of the file(s) in the prompt within "fences"  - a sequence of three back ticks placed at the start of a line. 

A fence start for a YAML block is "\`\`\`yaml" and end fence is "\`\`\`".
