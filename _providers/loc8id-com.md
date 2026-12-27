---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Loc8ID API – create and resolve precise location links programmatically, with API keys and webhooks.
  name: Loc8ID API
  slug: loc8id-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/loc8id-com/plans/loc8id-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/loc8id-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/loc8id-com/llms/loc8id-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loc8id-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/loc8id-com/well-known/loc8id-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/loc8id-com-security.txt
- group: agent
  href: https://artifacts.apis.io/loc8id-com/well-known/loc8id-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/loc8id-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/loc8id-com/hosts/loc8id-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loc8id-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/loc8id-com/vendors/loc8id-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loc8id-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://loc8id.com/terms
- group: operate
  title: ''
  type: Support
  url: https://loc8id.com/help
- group: auth
  title: ''
  type: Security
  url: https://loc8id.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://loc8id.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://loc8id.com/pricing
- group: start
  title: ''
  type: Login
  url: https://loc8id.com/login
- group: auth
  href: https://artifacts.apis.io/loc8id-com/security/loc8id-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/loc8id-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/loc8id-com/security/loc8id-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loc8id-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loc8id.com/
coverage:
  checked: '2026-11-17'
  detail: API documentation page loads a JavaScript app without providing a machine‑readable OpenAPI or GraphQL spec.
  evidence:
  - status: 200
    url: https://loc8id.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Loc8ID provides short, memorable codes that map to precise GPS coordinates, enabling users to share exact locations via links or QR codes. It addresses the problem of imprecise street addresses and vague location descriptions, offering a permanent digital address for doors, parking spots, and other specific points. The platform includes features like custom aliases, analytics, data export, and integration webhooks, serving industries such as delivery, real estate, and event planning.
image: https://loc8id.com/images/og-default.jpg
layout: provider
modified: '2026-11-17'
name: Loc8ID
nav: Providers
network: true
overview: 'Loc8ID is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Short Codes, GPS Precision, Real Estate, Deliveries, and Event.


  Loc8ID''s developer surface includes support, pricing, and 13 more developer resources.'
plans:
- name: Loc8ID Plans Pricing
  plan_count: 2
  slug: loc8id-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    base: 20.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.16
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 22.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loc8id-com/loc8id-com-2026-12-08T225110.png
security:
- kind: domain-security
  name: Loc8ID Domain Security
  slug: loc8id-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Loc8ID Vulnerability Disclosure
  slug: loc8id-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: loc8id-com
tags:
- Short Codes
- GPS Precision
- Real Estate
- Deliveries
- Event
- Field Service Management
- Travel & Tourism
website: https://loc8id.com/
---
