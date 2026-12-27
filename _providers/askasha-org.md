---
access_model:
  confidence: high
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: true
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: full
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Asha Agentic Access
  operation_count: 50
  slug: askasha-org-agentic-access
  summary_line: 50 operations · 25 acting
api_count: 1
apis:
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Ask an agent, stream the answer, and manage tasks.
  name: Asha A2A API
  slug: askasha-org-a2a-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Bring your own documents to an agent.
  name: Asha Agent knowledge API
  slug: askasha-org-agent-knowledge-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Drop-in `/v1/messages` for Anthropic SDKs.
  name: Asha Anthropic Compatible API
  slug: askasha-org-anthropic-compatible-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Cryptographic commitment to the corpus.
  name: Asha Audit API
  slug: askasha-org-audit-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Read, accept, and check the Business Associate Agreement.
  name: Asha BAA API
  slug: askasha-org-baa-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: The public benchmark register.
  name: Asha Benchmarks API
  slug: askasha-org-benchmarks-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Differential and triage decision support, claim verification, medication screening, evidence search and rerank.
  name: Asha Clinical tools API
  slug: askasha-org-clinical-tools-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Agent cards, the catalog, and health probes.
  name: Asha Discovery API
  slug: askasha-org-discovery-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Test a claim against the corpus.
  name: Asha Falsification API
  slug: askasha-org-falsification-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Create, check, rotate, and upgrade API keys.
  name: Asha Keys and billing API
  slug: askasha-org-keys-and-billing-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Move an existing integration to Asha by changing the host and the key.
  name: Asha Migration API
  slug: askasha-org-migration-api
- baseURL: https://api.askasha.org
  baseurl_source: declared
  description: Drop-in `/v1` routes for OpenAI SDKs.
  name: Asha Open AI Compatible API
  slug: askasha-org-openai-compatible-api
artifact_total: 30
common:
- group: agent
  href: https://artifacts.apis.io/askasha-org/agentic-access/askasha-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/askasha-org-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/askasha-org/rate-limits/askasha-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/askasha-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/askasha-org/plans/askasha-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askasha-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/askasha-org/rules/askasha-org-rules.yml
  title: ''
  type: Spectral
  url: rules/askasha-org-rules.yml
- group: design
  href: https://artifacts.apis.io/askasha-org/json-ld/askasha-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/askasha-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/askasha-org/vocabulary/askasha-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/askasha-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/askasha-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/askasha-org/data-model/askasha-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/askasha-org-data-model.yml
- group: build
  href: https://artifacts.apis.io/askasha-org/cli/askasha-org-cli.yml
  title: ''
  type: CLI
  url: cli/askasha-org-cli.yml
- group: operate
  href: https://artifacts.apis.io/askasha-org/changelog/askasha-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/askasha-org-changelog.yml
- group: design
  href: https://artifacts.apis.io/askasha-org/conventions/askasha-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/askasha-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/askasha-org/conventions/askasha-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/askasha-org-conventions.yml
- group: start
  href: https://artifacts.apis.io/askasha-org/sandbox/askasha-org-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/askasha-org-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/askasha-org/security/askasha-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/askasha-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/askasha-org/authentication/askasha-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/askasha-org-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://askasha.org/developers/docs/reference
- group: design
  href: https://artifacts.apis.io/askasha-org/lifecycle/askasha-org-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/askasha-org-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/askasha-org/errors/askasha-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/askasha-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/askasha-org/conformance/askasha-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/askasha-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/askasha-org/llms/askasha-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askasha-org-llms.txt
- group: other
  href: https://artifacts.apis.io/askasha-org/a2a/askasha-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/askasha-org-a2a.yml
- group: build
  href: https://artifacts.apis.io/askasha-org/mcp/askasha-org-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/askasha-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/askasha-org/mcp/askasha-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/askasha-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/askasha-org/well-known/askasha-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/askasha-org-security.txt
- group: auth
  href: https://artifacts.apis.io/askasha-org/well-known/askasha-org-dnai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/askasha-org-dnai-security.txt
- group: agent
  href: https://artifacts.apis.io/askasha-org/well-known/askasha-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askasha-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/askasha-org/hosts/askasha-org-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/askasha-org-hosts.yml
- group: build
  href: https://artifacts.apis.io/askasha-org/integrations/askasha-org-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/askasha-org-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/askasha-org/vendors/askasha-org-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/askasha-org-vendors.yml
- group: build
  href: https://artifacts.apis.io/askasha-org/packages/askasha-org-packages.yml
  title: ''
  type: SDKs
  url: packages/askasha-org-packages.yml
- group: build
  href: https://artifacts.apis.io/askasha-org/packages/askasha-org-packages.yml
  title: ''
  type: Packages
  url: packages/askasha-org-packages.yml
- group: company
  title: ''
  type: Website
  url: https://askasha.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://askasha.org/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://askasha.org/developers/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://askasha.org/developers/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://askasha.org/developers/docs/overview
- group: company
  title: ''
  type: Blog
  url: https://askasha.org/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DNAiOS
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/DNAiOS/asha
- group: commercial
  title: ''
  type: Pricing
  url: https://askasha.org/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askasha.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askasha.org/privacy/
- group: operate
  title: ''
  type: Support
  url: https://dnai.systems/support
- group: auth
  href: https://artifacts.apis.io/askasha-org/security/askasha-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/askasha-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/askasha-org/security/askasha-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askasha-org-domain-security.yml
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://askasha.org/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://askasha.org/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://askasha.org/privacy/
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://askasha.org/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://askasha.org/developers/docs/baa
created: '2026-12-24'
description: Asha (Asha|AI) is an evidence-based personal health AI built by DNAi Systems Co., answering medical questions for patients, caregivers and clinicians with cited sources, emergency detection and a physician-designed safety layer. Its developer API exposes the Asha engine over A2A v1.0 plus OpenAI- and Anthropic-compatible endpoints, clinical tools for claim verification, medication interaction checks, evidence search and rerank, a self-serve BAA flow, a benchmark register, and a command line that runs a local MCP server for coding agents.
image: https://askasha.org/asha-og-card.png
json_schemas:
- name: SignupRequest
  property_count: 5
  slug: askasha-org-api-routes-a2a-billing-signup-request
- name: SendMessageRequest
  property_count: 3
  slug: askasha-org-api-routes-a2a-send-message-request
- name: PreferencesRequest
  property_count: 7
  slug: askasha-org-preferences-request
- name: SendMessageResponse
  property_count: 1
  slug: askasha-org-send-message-response
- name: SignupResponse
  property_count: 10
  slug: askasha-org-signup-response
- name: URLIngestionRequest
  property_count: 3
  slug: askasha-org-urlingestion-request
jsonld:
- class_count: 21
  name: Askasha Org Context
  property_count: 64
  slug: askasha-org-context
layout: provider
mcp_servers:
- description: The asha command line (a single-file, standard-library Python script published by DNAi Systems at askasha.org/cli/asha) runs a Model Context Protocol server on stdio with `asha mcp`, letting coding ag
  name: Asha MCP server (asha CLI)
  slug: asha-mcp-server-asha-cli
modified: '2026-12-24'
name: Asha
nav: Providers
network: true
overview: 'Asha publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including A2A API, Agent knowledge API, Anthropic Compatible API, and 9 more. Tagged areas include AI health, Consumer Health, Medical AI, Health chatbot, and Clinical Support.


  The Asha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Asha''s developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 43 more developer resources.'
plans:
- name: Asha Plans Pricing
  plan_count: 2
  slug: askasha-org-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 9
  name: Asha Rate Limits
  slug: askasha-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Asha API Rules
  rule_count: 68
  severity_counts:
    error: 58
    hint: 0
    info: 3
    warn: 7
  slug: askasha-org-rules
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.43
      facet: regulatory
      mean: 12.1
      score: 41.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.89
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 81.3
    developer_ergonomics: 80.8
    discoverability: 81.7
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 41.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Asha Authentication
  slug: askasha-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Asha Domain Security
  slug: askasha-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Asha Vulnerability Disclosure
  slug: askasha-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: ask-cited-health-question
  slug: askasha-org-ask-cited-health-question
  url: https://artifacts.apis.io/askasha-org/skills/askasha-org-ask-cited-health-question.md
- name: check-medications-and-claims
  slug: askasha-org-check-medications-and-claims
  url: https://artifacts.apis.io/askasha-org/skills/askasha-org-check-medications-and-claims.md
- name: evidence-search-rerank
  slug: askasha-org-evidence-search-rerank
  url: https://artifacts.apis.io/askasha-org/skills/askasha-org-evidence-search-rerank.md
slug: askasha-org
tags:
- AI health
- Consumer Health
- Medical AI
- Health chatbot
- Clinical Support
- A2A
- OpenAI-Compatible
- Clinical Decision Support
website: https://askasha.org/
---
