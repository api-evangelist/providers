---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://crikk.com
  baseurl_source: declared
  description: Crikk API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Crikk API
  slug: crikk-com-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/crikk-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/crikk-com/plans/crikk-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crikk-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/crikk-com/rules/crikk-com-rules.yml
  title: ''
  type: Spectral
  url: rules/crikk-com-rules.yml
- group: design
  href: https://artifacts.apis.io/crikk-com/json-ld/crikk-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crikk-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/crikk-com/vocabulary/crikk-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crikk-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/crikk-com/data-model/crikk-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crikk-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/crikk-com/conventions/crikk-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crikk-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/crikk-com/authentication/crikk-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crikk-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/crikk-com/conformance/crikk-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crikk-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crikk-com/mcp/crikk-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crikk-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crikk-com/well-known/crikk-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crikk-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/crikk-com/hosts/crikk-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/crikk-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crikk.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crikk.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://crikk.com/pricing
- group: start
  title: ''
  type: Login
  url: https://api.crikk.com/login
- group: company
  title: ''
  type: Blog
  url: https://blog.crikk.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.crikk.com/api-access/mcp
- group: auth
  href: https://artifacts.apis.io/crikk-com/security/crikk-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crikk-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crikk.com/text-to-speech
- group: docs
  title: ''
  type: Documentation
  url: https://crikk.com/api-access/docs
coverage:
  checked: '2026-12-21'
  detail: API documentation is publicly available but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec was found.
  evidence:
  - status: 200
    url: https://api.crikk.com/api-access/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Crikk provides a free, unlimited text‑to‑speech service that converts written English into natural‑sounding audio using a large library of voices. Users can generate speech directly on the website without signing up, or create a free account for higher limits and API access. The platform offers both a free tier with 20,000 characters per month and a Pro tier with premium voices, higher character limits, and commercial usage rights. Crikk also publishes a REST API (v2) for programmatic audio generation, complete with documentation and an OAuth‑based MCP server for authentication.
image: https://crikk.com/assets/images/og-image.jpg
json_schemas:
- name: GetGenerateAudioLibraryAudioResponse
  property_count: 4
  slug: crikk-com-get-generate-audio-library-audio-response
- name: GetGenerateAudioLibraryProjectsResponse
  property_count: 4
  slug: crikk-com-get-generate-audio-library-projects-response
- name: GetGenerateAudioV2StatusJobidResponse
  property_count: 10
  slug: crikk-com-get-generate-audio-v2-status-jobid-response
- name: PostGenerateAudioRequest
  property_count: 7
  slug: crikk-com-post-generate-audio-request
- name: PostGenerateAudioResponse
  property_count: 2
  slug: crikk-com-post-generate-audio-response
- name: PostGenerateAudioV2Request
  property_count: 5
  slug: crikk-com-post-generate-audio-v2-request
jsonld:
- class_count: 9
  name: Crikk Com Context
  property_count: 21
  slug: crikk-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at crikk.com requiring OAuth.
  name: Crikk MCP Server
  slug: crikk-com-mcp-yml
modified: '2026-12-21'
name: Crikk
nav: Providers
network: true
overview: 'Crikk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Text-to-Speech, Free, Voice, and Cloud.


  The Crikk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Crikk''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: Crikk Plans Pricing
  plan_count: 3
  slug: crikk-com-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Crikk API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: crikk-com-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    base: 37.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.87
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 27.6
    developer_ergonomics: 41.2
    discoverability: 60.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Crikk Authentication
  slug: crikk-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Crikk Domain Security
  slug: crikk-com-domain-security
  summary_line: TLSv1.3
slug: crikk-com
tags:
- Text-to-Speech
- Free
- Voice
- Cloud
website: https://crikk.com/text-to-speech
---
