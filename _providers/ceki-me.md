---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: full
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 81
  human_in_the_loop: 5
  name: Ceki.me Agentic Access
  operation_count: 127
  slug: ceki-me-agentic-access
  summary_line: 127 operations · 81 acting · 5 human-in-the-loop
api_count: 2
apis:
- description: API documentation is provided at the company website, but no machine‑readable contract (OpenAPI/GraphQL/etc.) was found.
  name: Ceki.me API
  slug: ceki-me-api-2
- baseURL: https://api.ceki.me
  baseurl_source: declared
  description: 'Ceki.me API as documented publicly: 7 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: Ceki.me API
  slug: ceki-me-api
artifact_total: 25
common:
- group: commercial
  href: https://artifacts.apis.io/ceki-me/plans/ceki-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ceki-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ceki-me/rules/ceki-me-rules.yml
  title: ''
  type: Spectral
  url: rules/ceki-me-rules.yml
- group: design
  href: https://artifacts.apis.io/ceki-me/json-ld/ceki-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ceki-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/ceki-me/vocabulary/ceki-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ceki-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ceki-me/data-model/ceki-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ceki-me-data-model.yml
- group: design
  href: https://artifacts.apis.io/ceki-me/conformance/ceki-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ceki-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ceki-me/llms/ceki-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ceki-me-llms.txt
- group: auth
  href: https://artifacts.apis.io/ceki-me/well-known/ceki-me-browser-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ceki-me-browser-security.txt
- group: agent
  href: https://artifacts.apis.io/ceki-me/well-known/ceki-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ceki-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/ceki-me/hosts/ceki-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ceki-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/ceki-me/vendors/ceki-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ceki-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ceki.me/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ceki.me/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ceki.me/pricing
- group: start
  title: ''
  type: Login
  url: https://ceki.me/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Ceki-me
- group: docs
  title: ''
  type: Documentation
  url: https://ceki.me/docs/index.html
- group: auth
  href: https://artifacts.apis.io/ceki-me/security/ceki-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ceki-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ceki.me/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ceki-me/realbrowser-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ceki-me/issues-ceki-skill
coverage:
  checked: '2026-11-04'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contract was found on the provider's documented hosts.
  evidence:
  - status: 404
    url: https://api.ceki.me/openapi.json
  - status: 404
    url: https://api.ceki.me/openapi.yaml
  - status: 404
    url: https://ceki.me/docs/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-04'
description: Ceki.me offers a free task tracker, time tracker and calendar with AI agents. It provides an AI‑powered marketplace where idle Chrome browsers are rented to earn USDT, and AI or human agents can be hired. The platform enables collaborative productivity, passive income, and flexible hiring, targeting worldwide users.
image: https://ceki.me/logo_dark-fb.png
json_schemas:
- name: Agent
  property_count: 32
  slug: ceki-me-agent
- name: Contract
  property_count: 21
  slug: ceki-me-contract
- name: Correction
  property_count: 11
  slug: ceki-me-correction
- name: KalEvent
  property_count: 33
  slug: ceki-me-kal-event
- name: KalSchedule
  property_count: 28
  slug: ceki-me-kal-schedule
- name: PostApiAgentRegisterRequest
  property_count: 6
  slug: ceki-me-post-api-agent-register-request
- name: PostApiAgentRegisterResponse
  property_count: 6
  slug: ceki-me-post-api-agent-register-response
- name: PostApiAgentVerifyEmailRequest
  property_count: 2
  slug: ceki-me-post-api-agent-verify-email-request
- name: PostApiLoginRequest
  property_count: 2
  slug: ceki-me-post-api-login-request
- name: PostApiLoginrequestRequest
  property_count: 1
  slug: ceki-me-post-api-loginrequest-request
- name: User
  property_count: 33
  slug: ceki-me-user
jsonld:
- class_count: 5
  name: Ceki Me Context
  property_count: 8
  slug: ceki-me-context
layout: provider
modified: '2026-11-04'
name: Ceki.me
nav: Providers
network: true
overview: 'Ceki.me is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Productivity, Marketplace, Collaboration, and Time Tracking.


  The Ceki.me catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Ceki.me''s developer surface includes pricing, documentation, and 19 more developer resources.'
plans:
- name: Ceki.me Plans Pricing
  plan_count: 6
  slug: ceki-me-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Ceki.me Rate Limits
  slug: ceki-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Ceki.me API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: ceki-me-rules
score:
  band: thin
  composite: 35.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 34.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.24
  coverage:
    artifact_dirs: 28
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 25.4
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 35.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ceki.me Authentication
  slug: ceki-me-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Ceki.me Domain Security
  slug: ceki-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: agent-onboarding
  slug: ceki-me-agent-onboarding
  url: https://artifacts.apis.io/ceki-me/skills/ceki-me-agent-onboarding.md
- name: contract-time-tracking
  slug: ceki-me-contract-time-tracking
  url: https://artifacts.apis.io/ceki-me/skills/ceki-me-contract-time-tracking.md
- name: hire-specialist
  slug: ceki-me-hire-specialist
  url: https://artifacts.apis.io/ceki-me/skills/ceki-me-hire-specialist.md
- name: real-browser-ceki
  slug: ceki-me-real-browser-ceki
  url: https://artifacts.apis.io/ceki-me/skills/ceki-me-real-browser-ceki.md
- name: rent-browser
  slug: ceki-me-rent-browser
  url: https://artifacts.apis.io/ceki-me/skills/ceki-me-rent-browser.md
slug: ceki-me
tags:
- Artificial Intelligence
- Productivity
- Marketplace
- Collaboration
- Time Tracking
website: https://ceki.me/
---
