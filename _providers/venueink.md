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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/venueink/plans/venueink-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/venueink-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/venueink/hosts/venueink-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/venueink-hosts.yml
- group: build
  href: https://artifacts.apis.io/venueink/integrations/venueink-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/venueink-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/venueink/vendors/venueink-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/venueink-vendors.yml
- group: auth
  href: https://artifacts.apis.io/venueink/security/venueink-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venueink-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://venue.ink
- group: commercial
  title: ''
  type: Pricing
  url: https://www.venue.ink/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.venue.ink/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.venue.ink/owners-and-artists-terms
- group: company
  title: ''
  type: Blog
  url: https://www.venue.ink/blog
- group: start
  title: ''
  type: SignUp
  url: https://venue.ink/sign-up
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.venue.ink/privacy-policy
coverage:
  checked: '2026-12-24'
  detail: Venue.ink (Venue Live Technologies Inc.) is a consumer-facing tattoo booking app whose Webflow site and sitemap carry no developer, API or integration pages; api.venue.ink only answers a private status JSON at its root and venue.ink/docs falls through to the @handle profile route.
  evidence:
  - status: 200
    url: https://www.venue.ink/sitemap.xml
  - status: 200
    url: https://api.venue.ink/
  - status: 200
    url: https://venue.ink/@docs
  - status: 404
    url: https://www.venue.ink/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Venue provides a platform for tattoo artists to manage booking requests, calendar scheduling, deposits, payments, and client communications in one place. Artists can upload flash artwork, share personalized booking links, customize booking forms, and receive text reminders. The service integrates with Stripe for payouts and charges a 10% client‑paid booking fee, with an optional subscription to reduce the fee.
layout: provider
modified: '2026-12-24'
name: Venue.ink
nav: Providers
network: true
overview: 'Venue.ink is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tattoo Booking, Scheduling, Payments, Appointments, and Deposits.


  Venue.ink''s developer surface includes pricing, engineering blog, signup flow, and 9 more developer resources.'
plans:
- name: Venue.ink Plans Pricing
  plan_count: 4
  slug: venueink-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 19.5
      score: 12.2
      weight: 0.15
    base: 17.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Venue.ink Domain Security
  slug: venueink-domain-security
  summary_line: TLSv1.3 · DMARC
slug: venueink
tags:
- Tattoo Booking
- Scheduling
- Payments
- Appointments
- Deposits
- Creator Economy
website: https://venue.ink
---
