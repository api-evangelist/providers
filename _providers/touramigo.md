---
access_model:
  confidence: low
  gated_conflict: 'x-api-posture: private but 1 published API entry'
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Tour Amigo''s bookable two-way partner API powers its API-powered channel manager. Operators expose tours, availability, and bookings either directly to their own distribution partners or through Tour '
  name: Tour Amigo Partner API
  slug: tour-amigo-partner-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://touramigo.com
- group: company
  title: ''
  type: Blog
  url: https://www.touramigo.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.touramigo.com/blog-feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.touramigo.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.touramigo.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.touramigo.com/faq
- group: operate
  title: ''
  type: Contact
  url: https://www.touramigo.com/contact
- group: start
  title: ''
  type: Login
  url: https://hermes.touramigo.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/touramigo
- group: agent
  href: https://artifacts.apis.io/touramigo/llms/touramigo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/touramigo-llms.txt
- group: agent
  href: https://artifacts.apis.io/touramigo/well-known/touramigo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/touramigo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/touramigo/security/touramigo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/touramigo-domain-security.yml
- group: other
  href: https://artifacts.apis.io/touramigo/privacy/touramigo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/touramigo-privacy-policy.yml
created: '2026-07-17'
description: Tour Amigo is a cloud-based booking and operations platform for multi-day tour operators, destination management companies (DMCs), and river and expedition cruise operators. The platform covers itinerary building, supplier and contract management, direct online selling, agent and customer portals, financial management with native Xero integration, and an API-powered channel manager that distributes tours to partners such as GetYourGuide, TourRadar, and Tourhub. Backed by 500 Global, with core markets in Australia, New Zealand, and Europe.
image: https://static.wixstatic.com/media/e37235_1fe7930ec2c0433cb4e114417ca420ca~mv2.png
layout: provider
modified: '2026-07-21'
name: TourAmigo
nav: Providers
network: true
overview: 'TourAmigo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, Tours, Booking, Tour Operators, and Cruises.


  TourAmigo''s developer surface includes engineering blog, pricing, support, and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 15.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.34
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/touramigo/touramigo-2026-09-02T163951.png
security:
- kind: domain-security
  name: TourAmigo Domain Security
  slug: touramigo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: touramigo
tags:
- Travel
- Tours
- Booking
- Tour Operators
- Cruises
- Destination Management
- Channel Manager
- Software-as-a-Service
website: https://touramigo.com
---
