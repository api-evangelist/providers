---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 138
  human_in_the_loop: 8
  name: DecimalAI Agentic Access
  operation_count: 337
  slug: decimal-ai-agentic-access
  summary_line: 337 operations · 138 acting · 8 human-in-the-loop
api_count: 1
apis:
- description: Public, read-only remote MCP server (ai.decimal/skill-intelligence) that lets an AI app search, inspect and rank published skill evidence from the DecimalAI registry and browse role packs, with no acc
  name: DecimalAI Skill Intelligence MCP Server
  slug: skill-intelligence-mcp
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The agent config API from DecimalAI, for agent config.
  name: DecimalAI agent config API
  slug: decimal-ai-agent-config-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: List and inspect agents, plus their multi-agent topology (orchestrator → sub-agent edges discovered from traces). Agents are identified by a stable agent_name string set in your SDK init() call.
  name: DecimalAI Agents API
  slug: decimal-ai-agents-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The annotations API from DecimalAI, for annotations.
  name: DecimalAI Annotations API
  slug: decimal-ai-annotations-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The api-keys API from DecimalAI, for api-keys.
  name: DecimalAI API Keys API
  slug: decimal-ai-api-keys-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The audit-log API from DecimalAI, for audit-log.
  name: DecimalAI Audit Log API
  slug: decimal-ai-audit-log-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The auth API from DecimalAI, for auth.
  name: DecimalAI Auth API
  slug: decimal-ai-auth-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The badges API from DecimalAI, for badges.
  name: DecimalAI Badges API
  slug: decimal-ai-badges-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The billing API from DecimalAI, for billing.
  name: DecimalAI Billing API
  slug: decimal-ai-billing-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The changelog API from DecimalAI, for changelog.
  name: DecimalAI Changelog API
  slug: decimal-ai-changelog-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The contract-violations API from DecimalAI, for contract-violations.
  name: DecimalAI Contract Violations API
  slug: decimal-ai-contract-violations-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The costs API from DecimalAI, for costs.
  name: DecimalAI Costs API
  slug: decimal-ai-costs-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: Build versioned SFT/DPO training datasets from manifest-classified, eval-scored traces. Datasets are reproducible — each version locks the manifest and filter set used to build it. Export as JSONL, Pa
  name: DecimalAI Datasets API
  slug: decimal-ai-datasets-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The email API from DecimalAI, for email.
  name: DecimalAI Email API
  slug: decimal-ai-email-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: Push, fetch, and aggregate per-trace evaluation scores. Scores carry source provenance (built-in, DeepEval, LangSmith, custom) and feed the unified decision engine, which produces a keep / repair / re
  name: DecimalAI Eval Scores API
  slug: decimal-ai-eval-scores-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The evaluators API from DecimalAI, for evaluators.
  name: DecimalAI Evaluators API
  slug: decimal-ai-evaluators-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The evergreen API from DecimalAI, for evergreen.
  name: DecimalAI Evergreen API
  slug: decimal-ai-evergreen-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: 'Bulk-import historical traces from another observability platform or a JSONL backup. Useful for migrating from LangSmith / Braintrust / Langfuse. Duplicate trace IDs are silently skipped — re-running '
  name: DecimalAI Import API
  slug: decimal-ai-import-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The install API from DecimalAI, for install.
  name: DecimalAI Install API
  slug: decimal-ai-install-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: Register and inspect manifest versions. A manifest is a snapshot of your agent's structural identity (tools, prompts, models, skills) at a point in time. The SDK registers manifests automatically; the
  name: DecimalAI Manifests API
  slug: decimal-ai-manifests-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The multi-agent-training API from DecimalAI, for multi-agent-training.
  name: DecimalAI Multi Agent Training API
  slug: decimal-ai-multi-agent-training-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The organization API from DecimalAI, for organization.
  name: DecimalAI Organization API
  slug: decimal-ai-organization-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The policies API from DecimalAI, for policies.
  name: DecimalAI Policies API
  slug: decimal-ai-policies-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The projects API from DecimalAI, for projects.
  name: DecimalAI Projects API
  slug: decimal-ai-projects-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: Browse and install published skills from the public skills registry. Each registry skill carries a SkillScore — an evidence-tiered quality composite computed from real-world evals, benchmarks, and rat
  name: DecimalAI Registry API
  slug: decimal-ai-registry-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The regression API from DecimalAI, for regression.
  name: DecimalAI Regression API
  slug: decimal-ai-regression-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The repair API from DecimalAI, for repair.
  name: DecimalAI Repair API
  slug: decimal-ai-repair-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: Re-execute historical traces against a new manifest version. Replay is the deferred-future capability for behavioral verification of agent changes. The SDK creates a replay batch, your worker executes
  name: DecimalAI Replay API
  slug: decimal-ai-replay-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The settings API from DecimalAI, for settings.
  name: DecimalAI Settings API
  slug: decimal-ai-settings-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The skill-attachments API from DecimalAI, for skill-attachments.
  name: DecimalAI Skill Attachments API
  slug: decimal-ai-skill-attachments-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: Manage reusable instruction blocks (SKILL.md files) that modify agent behavior. Skills are first-class manifest components — changes to a skill appear in your regression-check impact reports. Use thes
  name: DecimalAI Skills API
  slug: decimal-ai-skills-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: Ingest, search, and inspect agent execution traces. A trace is the atomic unit of the platform — every other feature (evaluation, compatibility scoring, dataset building) operates on traces. Each trac
  name: DecimalAI Traces API
  slug: decimal-ai-traces-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The training API from DecimalAI, for training.
  name: DecimalAI Training API
  slug: decimal-ai-training-api
- baseURL: https://api.decimal.ai
  baseurl_source: declared
  description: The workspaces API from DecimalAI, for workspaces.
  name: DecimalAI Workspaces API
  slug: decimal-ai-workspaces-api
artifact_total: 52
common:
- group: build
  href: https://artifacts.apis.io/decimal-ai/integrations/decimal-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/decimal-ai-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/decimal-ai/agentic-access/decimal-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/decimal-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/decimal-ai/rate-limits/decimal-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/decimal-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/decimal-ai/plans/decimal-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/decimal-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/decimal-ai/rules/decimal-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/decimal-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/decimal-ai/json-ld/decimal-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/decimal-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/decimal-ai/vocabulary/decimal-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/decimal-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/decimal-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/decimal-ai/data-model/decimal-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/decimal-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/decimal-ai/cli/decimal-ai-cli.yml
  title: ''
  type: CLI
  url: cli/decimal-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/decimal-ai/changelog/decimal-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/decimal-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/decimal-ai/conventions/decimal-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/decimal-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/decimal-ai/conventions/decimal-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/decimal-ai-conventions.yml
- group: start
  href: https://artifacts.apis.io/decimal-ai/sandbox/decimal-ai-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/decimal-ai-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/decimal-ai/security/decimal-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/decimal-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/decimal-ai/security/decimal-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/decimal-ai-vulnerability-disclosure.yml
- group: operate
  href: https://artifacts.apis.io/decimal-ai/lifecycle/decimal-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/decimal-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/decimal-ai/lifecycle/decimal-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/decimal-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/decimal-ai/errors/decimal-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/decimal-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/decimal-ai/conformance/decimal-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/decimal-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/decimal-ai/llms/decimal-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/decimal-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/decimal-ai/a2a/decimal-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/decimal-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/decimal-ai/mcp/decimal-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/decimal-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/decimal-ai/mcp/decimal-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/decimal-ai-mcp.yml
- group: auth
  href: https://artifacts.apis.io/decimal-ai/well-known/decimal-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/decimal-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/decimal-ai/well-known/decimal-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/decimal-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/decimal-ai/hosts/decimal-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/decimal-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/decimal-ai/vendors/decimal-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/decimal-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/decimal-ai/packages/decimal-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/decimal-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/decimal-ai/packages/decimal-ai-packages.yml
  title: ''
  type: Packages
  url: packages/decimal-ai-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://app.decimal.ai/security
- group: auth
  href: https://artifacts.apis.io/decimal-ai/authentication/decimal-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/decimal-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/decimal-ai/security/decimal-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decimal-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://decimal.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.decimal.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.decimal.ai/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.decimal.ai/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.decimal.ai/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://decimal.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/decimal-labs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.decimal.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.decimal.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://app.decimal.ai
- group: start
  title: ''
  type: Portal
  url: https://app.decimal.ai/skills
- group: build
  title: ''
  type: SDK
  url: https://pypi.org/project/decimalai/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://docs.decimal.ai/llms.txt
- group: other
  title: ''
  type: DataResidency
  url: https://docs.decimal.ai/security
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://docs.decimal.ai/security
created: '2026-12-24'
description: DecimalAI runs a public registry of agent skills (SKILL.md files) with test results, so a developer can see what a skill changes before adding it to an existing agent. The platform API at api.decimal.ai covers the skills registry and Skills Router, agent configuration and versioned manifests, trace ingestion and search, evaluation scores, regression and compatibility checks, repair and replay, datasets and fine-tuning, and billing. A public read-only MCP server exposes the registry's skill evidence and role packs, and a Python SDK and CLI ship on PyPI.
image: https://framerusercontent.com/images/PRB8agyjaF8CQmoEES5mJuEbNk.png
json_schemas:
- name: CreateAgentRequest
  property_count: 8
  slug: decimal-ai-create-agent-request
- name: CreateSkillRequest
  property_count: 19
  slug: decimal-ai-create-skill-request
- name: SkillDetail
  property_count: 49
  slug: decimal-ai-skill-detail
- name: SubscriptionChangeReview
  property_count: 21
  slug: decimal-ai-subscription-change-review
- name: SyncSkillsRequest
  property_count: 9
  slug: decimal-ai-sync-skills-request
- name: UpdateSkillRequest
  property_count: 16
  slug: decimal-ai-update-skill-request
jsonld:
- class_count: 93
  name: Decimal Ai Context
  property_count: 305
  slug: decimal-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.decimal.ai; 5 tools listed.
  name: DecimalAI Skill Intelligence MCP server
  slug: decimalai-skill-intelligence-mcp-server
modified: '2026-12-24'
name: DecimalAI
nav: Providers
network: true
overview: 'DecimalAI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including agent config API, Agents API, Annotations API, and 31 more. Tagged areas include Company, Agent Skills, AI Agents, MCP, and Observability.


  The DecimalAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DecimalAI''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 41 more developer resources.'
plans:
- name: DecimalAI Plans Pricing
  plan_count: 4
  slug: decimal-ai-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 9
  name: DecimalAI Rate Limits
  slug: decimal-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: DecimalAI API Rules
  rule_count: 59
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 13
  slug: decimal-ai-rules
score:
  band: exemplar
  composite: 73.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.89
      facet: regulatory
      mean: 15.1
      score: 41.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 67.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 73.81
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 73.8
    discoverability: 85.0
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 33
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: DecimalAI Authentication
  slug: decimal-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: DecimalAI Domain Security
  slug: decimal-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DecimalAI Vulnerability Disclosure
  slug: decimal-ai-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: DecimalAI Trust Center
  slug: decimal-ai-trust-center
  summary_line: trust center published
skill_count: 2
skills:
- name: find-and-install-a-skill
  slug: decimal-ai-find-and-install-a-skill
  url: https://artifacts.apis.io/decimal-ai/skills/decimal-ai-find-and-install-a-skill.md
- name: roll-back-an-agent-manifest
  slug: decimal-ai-roll-back-an-agent-manifest
  url: https://artifacts.apis.io/decimal-ai/skills/decimal-ai-roll-back-an-agent-manifest.md
slug: decimal-ai
tags:
- Company
- Agent Skills
- AI Agents
- MCP
- Observability
- Evaluation
- Artificial Intelligence
website: https://decimal.ai/
---
