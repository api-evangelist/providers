---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: EvidenceMD Agentic Access
  operation_count: 2
  slug: evidencemd-ai-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://evidencemd.ai/api/v1
  baseurl_source: declared
  description: OpenAI-compatible chat completions API for clinical questions, differential diagnosis, prior authorization and appeal letters, and patient education. Answers reason step by step and carry inline citat
  name: EvidenceMD API
  slug: evidencemd-api
- description: Official remote MCP server that brings EvidenceMD clinical reasoning into Claude, Claude Code, Codex and Cursor through a clinical_reasoning tool; users sign in with an EvidenceMD account through OAut
  name: EvidenceMD MCP Server
  slug: evidencemd-mcp
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/evidencemd-ai/vendors/evidencemd-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/evidencemd-ai-vendors.yml
- group: agent
  href: https://artifacts.apis.io/evidencemd-ai/agentic-access/evidencemd-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/evidencemd-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/evidencemd-ai/rate-limits/evidencemd-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/evidencemd-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/evidencemd-ai/plans/evidencemd-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evidencemd-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/evidencemd-ai/rules/evidencemd-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/evidencemd-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/evidencemd-ai/json-ld/evidencemd-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/evidencemd-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/evidencemd-ai/vocabulary/evidencemd-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/evidencemd-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/evidencemd-ai/data-model/evidencemd-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/evidencemd-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/evidencemd-ai/conventions/evidencemd-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evidencemd-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://evidencemd.ai/trust
- group: design
  href: https://artifacts.apis.io/evidencemd-ai/lifecycle/evidencemd-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/evidencemd-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/evidencemd-ai/errors/evidencemd-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/evidencemd-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/evidencemd-ai/conformance/evidencemd-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evidencemd-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evidencemd-ai/llms/evidencemd-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evidencemd-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/evidencemd-ai/mcp/evidencemd-ai-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/evidencemd-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/evidencemd-ai/mcp/evidencemd-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evidencemd-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/evidencemd-ai/well-known/evidencemd-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evidencemd-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/evidencemd-ai/hosts/evidencemd-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/evidencemd-ai-hosts.yml
- group: other
  title: ''
  type: Leadership
  url: https://evidencemd.ai/team
- group: auth
  href: https://artifacts.apis.io/evidencemd-ai/authentication/evidencemd-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evidencemd-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/evidencemd-ai/security/evidencemd-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/evidencemd-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/evidencemd-ai/security/evidencemd-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evidencemd-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evidencemd.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://evidencemd.ai/developers/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://evidencemd.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://evidencemd.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://evidencemd.ai/developers/sign-up
- group: company
  title: ''
  type: Blog
  url: https://evidencemd.ai/blogs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EvidenceMD-INC
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evidencemd.ai/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evidencemd.ai/privacy-policy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://evidencemd.ai/llms.txt
- group: other
  title: ''
  type: APIsJSON
  url: https://evidencemd.ai/apis.json
- group: build
  title: ''
  type: CodeExamples
  url: https://github.com/EvidenceMD-INC/evidencemd-api-examples
created: '2026-12-17'
description: EvidenceMD Inc. builds a clinical reasoning AI for healthcare professionals that searches peer-reviewed papers and clinical guidelines and answers with a step-by-step chain of reasoning and a citation for every claim. Its developer platform offers an OpenAI-compatible chat completions API (evidencemd-fast, evidencemd-pro and evidencemd-deep models) with streaming, JSON mode and inline citations, priced per request with prepaid credits, plus an official remote MCP server secured with OAuth 2.1 that exposes a clinical_reasoning tool to Claude, Codex and Cursor.
image: https://evidencemd.ai/website/brand-icon.png
json_schemas:
- name: ChatCompletionRequest
  property_count: 9
  slug: evidencemd-ai-chat-completion-request
- name: ChatCompletionResponse
  property_count: 6
  slug: evidencemd-ai-chat-completion-response
- name: ListModelsResponse
  property_count: 2
  slug: evidencemd-ai-list-models-response
jsonld:
- class_count: 7
  name: Evidencemd Ai Context
  property_count: 20
  slug: evidencemd-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at evidencemd.ai requiring OAuth; 1 tool listed.
  name: EvidenceMD MCP Server
  slug: evidencemd-mcp-server
modified: '2026-12-17'
name: EvidenceMD
nav: Providers
network: true
overview: 'EvidenceMD publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs. Tagged areas include Healthcare, Clinical Reasoning, Clinical Decision Support, Medical AI, and Citations.


  The EvidenceMD catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  EvidenceMD''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, code examples, and 28 more developer resources.'
plans:
- name: EvidenceMD Plans Pricing
  plan_count: 4
  slug: evidencemd-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: EvidenceMD Rate Limits
  slug: evidencemd-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: EvidenceMD API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: evidencemd-ai-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.67
  coverage:
    artifact_dirs: 22
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 87.4
    developer_ergonomics: 44.2
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: EvidenceMD Authentication
  slug: evidencemd-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: EvidenceMD Domain Security
  slug: evidencemd-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: EvidenceMD Trust Center
  slug: evidencemd-ai-trust-center
  summary_line: SOC 2, HIPAA
slug: evidencemd-ai
tags:
- Healthcare
- Clinical Reasoning
- Clinical Decision Support
- Medical AI
- Citations
- OpenAI-Compatible
- MCP
website: https://evidencemd.ai/
---
