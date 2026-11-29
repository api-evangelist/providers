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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    pagination_ratio: partial
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: aicdapi-com Agentic Access
  operation_count: 21
  slug: aicdapi-com-agentic-access
  summary_line: 21 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: Classified local-government agenda items.
  name: aicdapi-com Agenda hits API
  slug: aicdapi-com-agenda-hits-api
- baseURL: /
  baseurl_source: spec
  description: Frozen exports, durable changes, current records and source health.
  name: aicdapi-com Customer civic data API
  slug: aicdapi-com-customer-civic-data-api
- baseURL: /
  baseurl_source: spec
  description: Report a missing public record and follow what happened to the report.
  name: aicdapi-com Data reports API
  slug: aicdapi-com-data-reports-api
- baseURL: /
  baseurl_source: spec
  description: The Model Context Protocol transport and its tools.
  name: aicdapi-com MCP API
  slug: aicdapi-com-mcp-api
- baseURL: /
  baseurl_source: spec
  description: The machine-readable specification and the agent Markdown reference.
  name: aicdapi-com Public API specification API
  slug: aicdapi-com-public-api-specification-api
- baseURL: /
  baseurl_source: spec
  description: Dated evidence about possible DFW civic-data sources and research gaps.
  name: aicdapi-com Research coverage API
  slug: aicdapi-com-research-coverage-api
- baseURL: /
  baseurl_source: spec
  description: Public source coverage and ingestion health.
  name: aicdapi-com Sources API
  slug: aicdapi-com-sources-api
artifact_total: 34
common:
- group: agent
  href: https://artifacts.apis.io/aicdapi-com/agentic-access/aicdapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aicdapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/aicdapi-com/plans/aicdapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aicdapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aicdapi-com/rules/aicdapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/aicdapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/aicdapi-com/json-ld/aicdapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aicdapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/aicdapi-com/vocabulary/aicdapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aicdapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aicdapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aicdapi-com/data-model/aicdapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aicdapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/aicdapi-com/conventions/aicdapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/aicdapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/aicdapi-com/conventions/aicdapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aicdapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aicdapi-com/authentication/aicdapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aicdapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/aicdapi-com/errors/aicdapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aicdapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aicdapi-com/conformance/aicdapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aicdapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aicdapi-com/llms/aicdapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aicdapi-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/aicdapi-com/well-known/aicdapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aicdapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/aicdapi-com/hosts/aicdapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aicdapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/aicdapi-com/vendors/aicdapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aicdapi-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aicdapi-com/security/aicdapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aicdapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aicdapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://aicdapi.com/help
- group: docs
  title: ''
  type: APIReference
  url: https://aicdapi.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://aicdapi.com/help/getting-started
- group: operate
  title: ''
  type: Support
  url: https://aicdapi.com/help
- group: company
  title: ''
  type: Blog
  url: https://aicdapi.com/articles
- group: commercial
  title: ''
  type: Pricing
  url: https://aicdapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aicdapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aicdapi.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://aicdapi.com/sign-up
- group: commercial
  href: https://artifacts.apis.io/aicdapi-com/terms/aicdapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aicdapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aicdapi-com/privacy/aicdapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aicdapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aicdapi-com/eligibility/aicdapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aicdapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aicdapi-com/ai-preferences/aicdapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aicdapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aicdapi-com/data-license/aicdapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aicdapi-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://aicdapi.com/api/mcp
  - status: 200
    url: https://aicdapi.com/
  reason: partner-login
  state: gated
created: '2026-10-30'
description: AICD API (aicdapi.com) provides an API and MCP server for searching civic records from Dallas–Fort Worth municipalities, linking to original government sources. It offers public no‑key endpoints for upcoming agenda hits and source status, with paid plans for full access.
finops:
- has_sources: true
  method: derived
  name: aicdapi-com Finops
  primary_unit: seat
  service_category: ''
  slug: aicdapi-com-finops
  template: false
image: https://aicdapi.com/brand/aicdapi-records-og.png
json_schemas:
- name: AgendaHitDetailEnvelope
  property_count: 2
  slug: aicdapi-com-agenda-hit-detail-envelope
- name: AgendaHitListEnvelope
  property_count: 2
  slug: aicdapi-com-agenda-hit-list-envelope
- name: CadenceEnvelope
  property_count: 2
  slug: aicdapi-com-cadence-envelope
- name: CivicChangeItem
  property_count: 0
  slug: aicdapi-com-civic-change-item
- name: CivicHealth
  property_count: 4
  slug: aicdapi-com-civic-health
- name: CivicSnapshotItem
  property_count: 0
  slug: aicdapi-com-civic-snapshot-item
- name: DataReportInput
  property_count: 8
  slug: aicdapi-com-data-report-input
- name: DataReportStatusEnvelope
  property_count: 1
  slug: aicdapi-com-data-report-status-envelope
- name: FeedSubscriptionCollectionEnvelope
  property_count: 1
  slug: aicdapi-com-feed-subscription-collection-envelope
- name: GetOpenApiDocumentResponse
  property_count: 1
  slug: aicdapi-com-get-open-api-document-response
- name: PostMcpJsonRpcRequest
  property_count: 4
  slug: aicdapi-com-post-mcp-json-rpc-request
- name: PostMcpJsonRpcResponse
  property_count: 3
  slug: aicdapi-com-post-mcp-json-rpc-response
- name: ResearchCoverageEnvelope
  property_count: 2
  slug: aicdapi-com-research-coverage-envelope
- name: SourceStatusListEnvelope
  property_count: 2
  slug: aicdapi-com-source-status-list-envelope
- name: UpcomingAgendaHitsEnvelope
  property_count: 2
  slug: aicdapi-com-upcoming-agenda-hits-envelope
jsonld:
- class_count: 61
  name: Aicdapi Com Context
  property_count: 180
  slug: aicdapi-com-context
layout: provider
modified: '2026-10-30'
name: aicdapi-com
nav: Providers
network: true
overview: 'aicdapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agenda hits API, Customer civic data API, Data reports API, and 4 more. Tagged areas include Company, Civic Data, Government, and MCP.


  The aicdapi-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  aicdapi-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 25 more developer resources.'
plans:
- name: aicdapi-com Plans Pricing
  plan_count: 3
  slug: aicdapi-com-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: aicdapi-com Rate Limits
  slug: aicdapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: aicdapi-com API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 3
  slug: aicdapi-com-rules
scopes:
- name: aicdapi-com Scopes
  scope_count: 0
  slug: aicdapi-com-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 56.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 13.3
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.44
  coverage:
    artifact_dirs: 44
    catalog_earned: 75.8
    catalog_earned_first_party: 20.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 71.0
    developer_ergonomics: 49.4
    discoverability: 55.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/aicdapi-com/aicdapi-com-2026-11-03T120447.png
security:
- kind: authentication
  name: aicdapi-com Authentication
  slug: aicdapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: aicdapi-com Domain Security
  slug: aicdapi-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: aicdapi-com-data-reports-submit-and-check
  slug: aicdapi-com-data-reports-submit-and-check
- name: aicdapi-com-list-public-source-statuses
  slug: aicdapi-com-list-public-source-statuses
- name: aicdapi-com-subscribe-and-poll-feed
  slug: aicdapi-com-subscribe-and-poll-feed
slug: aicdapi-com
tags:
- Company
- Civic Data
- Government
- MCP
website: https://aicdapi.com/
---
