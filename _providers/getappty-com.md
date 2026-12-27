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
- description: Appty provides booking and payment APIs as described in the developer portal.
  name: Appty API
  slug: appty-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/getappty-com/llms/getappty-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getappty-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getappty-com/well-known/getappty-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getappty-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getappty-com/hosts/getappty-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getappty-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getappty-com/vendors/getappty-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getappty-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getappty.com/terms
- group: operate
  title: ''
  type: Support
  url: https://getappty.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getappty.com/privacy
- group: start
  title: ''
  type: Login
  url: https://getappty.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://getappty.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getappty.com/developers
- group: auth
  href: https://artifacts.apis.io/getappty-com/security/getappty-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getappty-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getappty.com/
coverage:
  checked: '2026-11-09'
  detail: The developer portal provides HTML documentation but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract is published.
  evidence:
  - status: 200
    url: https://getappty.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Appty provides a unified platform for service providers to manage bookings, payments, invoices, group classes, and reminders. Users can share a simple link for clients to book and pay, while providers gain full visibility into appointments and financials. The service targets tutors, trainers, mentors, freelancers, and other professionals seeking an all‑in‑one scheduling and payment solution.
image: https://getappty.com/opengraph-image?76aecb0fe2e66c9c
layout: provider
modified: '2026-11-09'
name: Appty
nav: Providers
network: true
overview: 'Appty is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Booking, Payments, Scheduling, Software-as-a-Service, and Service Providers.


  Appty''s developer surface includes support, documentation, and 10 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 19.5
      score: 13.9
      weight: 0.15
    base: 16.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 15.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getappty-com/getappty-com-2026-12-08T211949.png
security:
- kind: domain-security
  name: Appty Domain Security
  slug: getappty-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: getappty-com
tags:
- Booking
- Payments
- Scheduling
- Software-as-a-Service
- Service Providers
website: https://getappty.com/
---
