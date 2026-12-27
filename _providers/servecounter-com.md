---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/servecounter-com/plans/servecounter-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/servecounter-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/servecounter-com/llms/servecounter-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servecounter-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/servecounter-com/well-known/servecounter-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/servecounter-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/servecounter-com/hosts/servecounter-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/servecounter-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/servecounter-com/vendors/servecounter-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/servecounter-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.servecounter.com/signup?country=US
- group: auth
  href: https://artifacts.apis.io/servecounter-com/security/servecounter-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servecounter-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://servecounter.com/
- group: docs
  title: ''
  type: Documentation
  url: https://servecounter.com/en-us/help
- group: commercial
  title: ''
  type: Pricing
  url: https://servecounter.com/en-us/prices
- group: operate
  title: ''
  type: Help
  url: https://servecounter.com/en-us/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://servecounter.com/en-us/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://servecounter.com/en-us/privacy
coverage:
  checked: '2026-11-24'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://servecounter.com/en-us/help
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: ServeCounter provides cloud‑based booking software for appointment‑based businesses such as barbers, hairdressers, beauty salons, nail salons, tattoo studios, pet groomers, music studios, restaurants and takeaways. Users can manage calendars, point‑of‑sale, customer communications, staff scheduling, payments and reporting, with a pay‑per‑booking pricing model (1% of each service) and a free‑trial period. The platform supports multiple trades, multilingual interfaces, and integrates with AI assistants for scheduling assistance.
image: https://servecounter.com/images/og.png
layout: provider
modified: '2026-11-24'
name: ServeCounter
nav: Providers
network: true
overview: 'ServeCounter is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Booking, Software-as-a-Service, Appointment, Point-of-Sale, and Multi‑trade.


  ServeCounter''s developer surface includes signup flow, documentation, pricing, and 10 more developer resources.'
plans:
- name: ServeCounter Plans Pricing
  plan_count: 1
  slug: servecounter-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 16.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ServeCounter Domain Security
  slug: servecounter-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: servecounter-com
tags:
- Booking
- Software-as-a-Service
- Appointment
- Point-of-Sale
- Multi‑trade
website: https://servecounter.com/
---
