---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Oversia Agentic Access
  operation_count: 17
  slug: oversia-ai-agentic-access
  summary_line: 17 operations · 8 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP servers. The account server (OAuth 2.1 or API key) exposes log_decision, get_decision and list_held; the free server needs no sign-in and answers EU AI Act applicability, ex
  name: Oversia MCP Server
  slug: oversia-mcp
- baseURL: https://oversia.ai
  baseurl_source: declared
  description: The Approvals API from Oversia, for approvals.
  name: Oversia Approvals API
  slug: oversia-ai-approvals-api
- baseURL: https://oversia.ai
  baseurl_source: declared
  description: The Decisions API from Oversia, for decisions.
  name: Oversia Decisions API
  slug: oversia-ai-decisions-api
- baseURL: https://oversia.ai
  baseurl_source: declared
  description: The Evidence API from Oversia, for evidence.
  name: Oversia Evidence API
  slug: oversia-ai-evidence-api
- baseURL: https://oversia.ai
  baseurl_source: declared
  description: The Gate API from Oversia, for gate.
  name: Oversia Gate API
  slug: oversia-ai-gate-api
- baseURL: https://oversia.ai
  baseurl_source: declared
  description: The Reports API from Oversia, for reports.
  name: Oversia Reports API
  slug: oversia-ai-reports-api
- baseURL: https://oversia.ai
  baseurl_source: declared
  description: The Systems API from Oversia, for systems.
  name: Oversia Systems API
  slug: oversia-ai-systems-api
- baseURL: https://oversia.ai
  baseurl_source: declared
  description: The Usage API from Oversia, for usage.
  name: Oversia Usage API
  slug: oversia-ai-usage-api
- baseURL: https://oversia.ai
  baseurl_source: declared
  description: The Verify API from Oversia, for verify.
  name: Oversia Verify API
  slug: oversia-ai-verify-api
- baseURL: https://oversia.ai
  baseurl_source: declared
  description: The Webhooks API from Oversia, for webhooks.
  name: Oversia Webhooks API
  slug: oversia-ai-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Oversia Ai Webhooks
  slug: oversia-ai-webhooks
common:
- group: docs
  title: ''
  type: APIReference
  url: https://oversia.ai/docs
- group: agent
  href: https://artifacts.apis.io/oversia-ai/agentic-access/oversia-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oversia-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/oversia-ai/rate-limits/oversia-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/oversia-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/oversia-ai/plans/oversia-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oversia-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oversia-ai/rules/oversia-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/oversia-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/oversia-ai/json-ld/oversia-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oversia-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/oversia-ai/vocabulary/oversia-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oversia-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/oversia-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/oversia-ai/asyncapi/oversia-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oversia-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/oversia-ai/data-model/oversia-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oversia-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/oversia-ai/conventions/oversia-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/oversia-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/oversia-ai/conventions/oversia-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oversia-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oversia-ai/security/oversia-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/oversia-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oversia-ai/scopes/oversia-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oversia-ai-scopes.yml
- group: design
  href: https://artifacts.apis.io/oversia-ai/errors/oversia-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oversia-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oversia-ai/conformance/oversia-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oversia-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oversia-ai/llms/oversia-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oversia-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/oversia-ai/well-known/oversia-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oversia-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/oversia-ai/well-known/oversia-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oversia-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/oversia-ai/hosts/oversia-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oversia-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/oversia-ai/integrations/oversia-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oversia-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oversia-ai/vendors/oversia-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oversia-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/oversia-ai/packages/oversia-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/oversia-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/oversia-ai/packages/oversia-ai-packages.yml
  title: ''
  type: Packages
  url: packages/oversia-ai-packages.yml
- group: auth
  href: https://artifacts.apis.io/oversia-ai/authentication/oversia-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oversia-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oversia-ai/security/oversia-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oversia-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oversia-ai/security/oversia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oversia-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oversia.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://oversia.ai/docs
- group: operate
  title: ''
  type: Support
  url: https://oversia.ai/help
- group: commercial
  title: ''
  type: Pricing
  url: https://oversia.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://oversia.ai/signup
- group: start
  title: ''
  type: Login
  url: https://oversia.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oversia.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oversia.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sentinel-governance
- group: other
  title: ''
  type: Subprocessors
  url: https://oversia.ai/dpa
- group: other
  title: ''
  type: DataResidency
  url: https://oversia.ai/dpa
- group: operate
  title: ''
  type: IncidentNotification
  url: https://oversia.ai/dpa
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://oversia.ai/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://oversia.ai/privacy
created: '2026-12-24'
description: Oversia, a product of Sentinel Governance Ltd (company no. 17641998, England & Wales), is an EU AI Act compliance plugin and API for small and medium businesses. It keeps a sealed, verifiable record of every decision an AI system or agent makes, checks each decision against the business's own limits, holds risky ones until a person approves them, and issues single-use approval tokens a downstream service can verify before it pays, sends or signs. It ships a REST API with a published OpenAPI, an OAuth 2.1 account MCP server, a free no-sign-in MCP server answering EU AI Act questions, an OpenID CIBA poll-mode endpoint, and a free AI chatbot notice widget.
image: https://oversia.ai/icon-512.png
json_schemas:
- name: Decision
  property_count: 12
  slug: oversia-ai-decision
jsonld:
- class_count: 1
  name: Oversia Ai Context
  property_count: 12
  slug: oversia-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at oversia.ai requiring OAuth; 7 tools listed.
  name: Oversia MCP Server
  slug: oversia-ai-mcp-yml
modified: '2026-12-24'
name: Oversia
nav: Providers
network: true
overview: 'Oversia publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Approvals API, Decisions API, Evidence API, and 7 more. Tagged areas include Company, Artificial Intelligence, AI Governance, Compliance, and EU AI Act.


  The Oversia catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Oversia''s developer surface includes API reference, authentication, documentation, support, pricing, signup flow, and 35 more developer resources.'
plans:
- name: Oversia Plans Pricing
  plan_count: 4
  slug: oversia-ai-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 3
  name: Oversia Rate Limits
  slug: oversia-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Oversia API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: oversia-ai-rules
scopes:
- name: Oversia Scopes
  scope_count: 2
  slug: oversia-ai-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.24
      facet: regulatory
      mean: 15.1
      score: 56.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.52
  coverage:
    artifact_dirs: 26
    catalog_earned: 80.2
    catalog_earned_first_party: 24.0
    catalog_gap: 34.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 41.3
    discoverability: 85.0
    operational_transparency: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 9
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 56.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Oversia Authentication
  slug: oversia-ai-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Oversia Domain Security
  slug: oversia-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Oversia Vulnerability Disclosure
  slug: oversia-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: oversia-log-decision-before-acting
  slug: oversia-ai-log-decision-before-acting
  url: https://artifacts.apis.io/oversia-ai/skills/oversia-ai-log-decision-before-acting.md
- name: oversia-verify-human-approval
  slug: oversia-ai-verify-human-approval
  url: https://artifacts.apis.io/oversia-ai/skills/oversia-ai-verify-human-approval.md
slug: oversia-ai
tags:
- Company
- Artificial Intelligence
- AI Governance
- Compliance
- EU AI Act
- Human-in-the-loop
- MCP
- Agents
- Audit Trail
- Approvals
website: https://oversia.ai/
---
