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
    agent_skills: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for the Systema platform providing appointment booking, payment processing, and WhatsApp automation.
  name: Systema API
  slug: systema-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/scalesystema-app/llms/scalesystema-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scalesystema-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/scalesystema-app/well-known/scalesystema-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scalesystema-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/scalesystema-app/hosts/scalesystema-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scalesystema-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/scalesystema-app/vendors/scalesystema-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scalesystema-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scalesystema-app/security/scalesystema-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scalesystema-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scalesystema.app/
- group: company
  title: ''
  type: Blog
  url: https://scalesystema.app/blog
- group: start
  title: ''
  type: Login
  url: https://scalesystema.app/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scalesystema.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scalesystema.app/terms
created: '2026-11-23'
description: Systema provides software for small businesses, offering appointment booking, payment processing, and WhatsApp automation. The platform targets barbershops, salons, clinics, restaurants, and contractors, enabling AI-powered phone answering and automated messaging to streamline client interactions and payments.
layout: provider
modified: '2026-11-23'
name: Systema
nav: Providers
network: true
overview: 'Systema is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Booking, Payments, Point-of-Sale, Inventory, and Artificial Intelligence.


  Systema''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.98
      facet: regulatory
      mean: 19.5
      score: 13.0
      weight: 0.15
    base: 12.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.1
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Systema Domain Security
  slug: scalesystema-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scalesystema-app
tags:
- Booking
- Payments
- Point-of-Sale
- Inventory
- Artificial Intelligence
- Small Business Software
website: https://scalesystema.app/
---
