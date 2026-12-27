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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Preuve AI Agentic Access
  operation_count: 14
  slug: preuve-ai-agentic-access
  summary_line: 14 operations · 5 acting
api_count: 1
apis:
- baseURL: https://preuve.ai
  baseurl_source: declared
  description: Client work on a Consultant or Agency workspace (agency:read / agency:write).
  name: Preuve AI Agency API
  slug: preuve-ai-agency-api
- baseURL: https://preuve.ai
  baseurl_source: declared
  description: One idea at a time - create, poll, enrich, export.
  name: Preuve AI Analyses API
  slug: preuve-ai-analyses-api
- baseURL: https://preuve.ai
  baseurl_source: declared
  description: Up to five analyses in one idempotent batch.
  name: Preuve AI Batches API
  slug: preuve-ai-batches-api
- baseURL: https://preuve.ai
  baseurl_source: declared
  description: Unauthenticated documents that describe the API itself.
  name: Preuve AI Discovery API
  slug: preuve-ai-discovery-api
- baseURL: https://preuve.ai
  baseurl_source: declared
  description: Utilities that spend no scan quota.
  name: Preuve AI Tools API
  slug: preuve-ai-tools-api
artifact_total: 24
asyncapis:
- description: ''
  name: Preuve Ai Webhooks
  slug: preuve-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/preuve-ai/capabilities/preuve-ai-capability-edges.yml
  title: Preuve AI Business Capability Map
  type: CapabilityMap
  url: capabilities/preuve-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/preuve-ai/agentic-access/preuve-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/preuve-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/preuve-ai/rate-limits/preuve-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/preuve-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/preuve-ai/plans/preuve-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/preuve-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/preuve-ai/rules/preuve-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/preuve-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/preuve-ai/json-ld/preuve-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/preuve-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/preuve-ai/vocabulary/preuve-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/preuve-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/preuve-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/preuve-ai/asyncapi/preuve-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/preuve-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/preuve-ai/data-model/preuve-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/preuve-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/preuve-ai/conventions/preuve-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/preuve-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/preuve-ai/conventions/preuve-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/preuve-ai-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://preuve.ai/security
- group: auth
  href: https://artifacts.apis.io/preuve-ai/authentication/preuve-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/preuve-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/preuve-ai/errors/preuve-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/preuve-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/preuve-ai/conformance/preuve-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/preuve-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/preuve-ai/llms/preuve-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/preuve-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/preuve-ai/a2a/preuve-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/preuve-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/preuve-ai/well-known/preuve-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/preuve-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/preuve-ai/well-known/preuve-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/preuve-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/preuve-ai/hosts/preuve-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/preuve-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/preuve-ai/vendors/preuve-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/preuve-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/preuve-ai/packages/preuve-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/preuve-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/preuve-ai/packages/preuve-ai-packages.yml
  title: ''
  type: Packages
  url: packages/preuve-ai-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://preuve.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://preuve.ai/support
- group: auth
  title: ''
  type: Security
  url: https://preuve.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://preuve.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://preuve.ai/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PreuveAI
- group: company
  title: ''
  type: Blog
  url: https://preuve.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.preuve.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.preuve.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.preuve.ai/api-reference/introduction
- group: auth
  href: https://artifacts.apis.io/preuve-ai/security/preuve-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/preuve-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/preuve-ai/security/preuve-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/preuve-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/preuve-ai/security/preuve-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/preuve-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://preuve.ai/
created: '2026-11-21'
description: Preuve AI provides an AI-powered startup idea validation platform that tests business ideas before building. It aggregates real data from 60+ live sources to assess market demand, competition, and viability, delivering a free 60‑second scan with detailed reports. The service aims to help entrepreneurs make evidence‑based decisions, reducing risk and saving time and resources.
image: https://preuve.ai/og.jpg?v=8ed9c83fd7
json_schemas:
- name: AgencyContext
  property_count: 6
  slug: preuve-ai-agency-context
- name: AnalysisExport
  property_count: 8
  slug: preuve-ai-analysis-export
- name: AnalysisRun
  property_count: 26
  slug: preuve-ai-analysis-run
- name: ApiDiscovery
  property_count: 13
  slug: preuve-ai-api-discovery
- name: BatchExport
  property_count: 9
  slug: preuve-ai-batch-export
- name: CreateAgencyAnalysisRequest
  property_count: 9
  slug: preuve-ai-create-agency-analysis-request
jsonld:
- class_count: 25
  name: Preuve Ai Context
  property_count: 132
  slug: preuve-ai-context
layout: provider
modified: '2026-11-21'
name: Preuve AI
nav: Providers
network: true
overview: 'Preuve AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Agency API, Analyses API, Batches API, and 2 more. Tagged areas include Company, Artificial Intelligence, Startups, Validation, and Market Research.


  The Preuve AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Preuve AI''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, documentation, API reference, and 31 more developer resources.'
plans:
- name: Preuve AI Plans Pricing
  plan_count: 6
  slug: preuve-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 6
  name: Preuve AI Rate Limits
  slug: preuve-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Preuve AI API Rules
  rule_count: 67
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 3
  slug: preuve-ai-rules
score:
  band: strong
  composite: 62.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.2
  coverage:
    artifact_dirs: 29
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 74.9
    developer_ergonomics: 55.2
    discoverability: 83.9
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 62.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Preuve AI Authentication
  slug: preuve-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Preuve AI Domain Security
  slug: preuve-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Preuve AI Vulnerability Disclosure
  slug: preuve-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Preuve AI Trust Center
  slug: preuve-ai-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 3
skills:
- name: preuve-ai-agency-report-workflow
  slug: preuve-ai-agency-report-workflow
  url: https://artifacts.apis.io/preuve-ai/skills/preuve-ai-agency-report-workflow.md
- name: preuve-ai-analyze-workflow
  slug: preuve-ai-analyze-workflow
  url: https://artifacts.apis.io/preuve-ai/skills/preuve-ai-analyze-workflow.md
- name: preuve-ai-create-and-export-batch
  slug: preuve-ai-create-and-export-batch
  url: https://artifacts.apis.io/preuve-ai/skills/preuve-ai-create-and-export-batch.md
slug: preuve-ai
tags:
- Company
- Artificial Intelligence
- Startups
- Validation
- Market Research
- Software-as-a-Service
website: https://preuve.ai/
---
