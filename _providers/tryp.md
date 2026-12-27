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
- group: auth
  href: https://artifacts.apis.io/tryp/security/tryp-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/tryp-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/tryp/llms/tryp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryp-llms.txt
- group: other
  href: https://artifacts.apis.io/tryp/hosts/tryp-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tryp-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryp/vendors/tryp-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tryp-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tryp/security/tryp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tryp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tryp/security/tryp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryp-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tryp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.tryp.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://www.tryp.com/en/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryp.com/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryp.com/en/terms-and-conditions
coverage:
  checked: '2026-12-25'
  detail: Tryp.com is a consumer travel booking web and mobile app with no developer program; api.tryp.com, developers.tryp.com and docs.tryp.com do not resolve, and the only "partners" surface on the site is a paid TikTok creator program, not an integrator or API offering.
  evidence:
  - note: SPA catch-all returns "Not found | Tryp.com" title
    status: 200
    url: https://www.tryp.com/en/docs
  - note: SPA catch-all returns "Not found | Tryp.com" title
    status: 200
    url: https://www.tryp.com/en/developers
  - note: SPA catch-all returns "Not found | Tryp.com" title
    status: 200
    url: https://www.tryp.com/en/api
  - note: Travel Partners page is a paid TikTok/content creator program, not a developer or API partnership
    status: 200
    url: https://www.tryp.com/en/partners
  - note: DNS does not resolve
    status: 0
    url: https://api.tryp.com
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tryp.com is an all-in-one travel platform founded in 2020 in Odense, Denmark by six engineering students and now operated by Tryp.com LDA (NIF 518319776) from Lisbon, Portugal. It uses AI to scan flights, trains, buses, ferries, hotels and activities, builds multi-city and open-jaw itineraries, and organises bookings, automated check-in and 24/7 support in one web and mobile app for consumer travellers.
image: https://www.tryp.com/preview.png
layout: provider
modified: '2026-12-25'
name: Tryp.com
nav: Providers
network: true
overview: 'Tryp.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Travel, Flights, Hotels, and Trips.


  Tryp.com''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 11.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.76
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tryp.com Domain Security
  slug: tryp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tryp.com Vulnerability Disclosure
  slug: tryp-vulnerability-disclosure
  summary_line: no policy recorded
slug: tryp
tags:
- Company
- Travel
- Flights
- Hotels
- Trips
- Booking
- Metasearch
- Virtual Interlining
website: https://www.tryp.com/
---
