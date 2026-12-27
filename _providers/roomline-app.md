---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
    operation_distinctiveness: na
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
  score: 17.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer reference for Roomline API providing landlord app functionality.
  name: Roomline API
  slug: roomline-api
- baseURL: https://mcp.roomline.app
  baseurl_source: declared
  description: 'Roomline API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Roomline API
  slug: roomline-app-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/roomline-app/rules/roomline-app-rules.yml
  title: ''
  type: Spectral
  url: rules/roomline-app-rules.yml
- group: design
  href: https://artifacts.apis.io/roomline-app/vocabulary/roomline-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/roomline-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/roomline-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/roomline-app/conformance/roomline-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roomline-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roomline-app/well-known/roomline-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roomline-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/roomline-app/hosts/roomline-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roomline-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/roomline-app/vendors/roomline-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roomline-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://roomline.app/login
- group: auth
  href: https://artifacts.apis.io/roomline-app/security/roomline-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roomline-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roomline.app/
- group: docs
  title: ''
  type: Documentation
  url: https://roomline.app/docs
- group: company
  title: ''
  type: Blog
  url: https://roomline.app/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roomline.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roomline.app/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://roomline.app/docs/getting-started
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://roomline.app/api/mcp
  - status: 200
    url: https://roomline.app/
  reason: partner-login
  state: gated
created: '2026-11-23'
description: Roomline provides a landlord app that helps property managers track rent, tenants, leases, and bills. It offers features like rent payment tracking, lease document storage, automated reminders, and AI assistance via Claude or ChatGPT for rental queries. The platform supports a free trial and integrates with bank accounts for automatic rent collection, aiming to simplify property management for landlords and tenants alike.
image: https://roomline.app/share-image
layout: provider
modified: '2026-11-23'
name: Roomline
nav: Providers
network: true
overview: 'Roomline is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Tenant Screening, Commercial Property, and AI Assistant.


  The Roomline catalog on APIs.io includes 1 Spectral governance ruleset.


  Roomline''s developer surface includes documentation, engineering blog, getting-started guide, and 12 more developer resources.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Roomline API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: roomline-app-rules
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 17.9
      score: 13.1
      weight: 0.15
    base: 21.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.23
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 29.5
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 21.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Roomline Domain Security
  slug: roomline-app-domain-security
  summary_line: TLSv1.3
slug: roomline-app
tags:
- Tenant Screening
- Commercial Property
- AI Assistant
website: https://roomline.app/
---
