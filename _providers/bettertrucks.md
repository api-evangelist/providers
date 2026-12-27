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
api_count: 1
apis:
- description: Better Trucks provides a delivery platform API (no public machine‑readable contract found).
  name: Better Trucks API
  slug: better-trucks-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/bettertrucks/hosts/bettertrucks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bettertrucks-hosts.yml
- group: other
  href: https://artifacts.apis.io/bettertrucks/vendors/bettertrucks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bettertrucks-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bettertrucks.com/
- group: auth
  href: https://artifacts.apis.io/bettertrucks/security/bettertrucks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bettertrucks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bettertrucks.com
- group: company
  title: ''
  type: Blog
  url: https://www.bettertrucks.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.bettertrucks.com/resource-center
- group: start
  title: ''
  type: GettingStarted
  url: https://www.bettertrucks.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.bettertrucks.com/support
- group: operate
  title: ''
  type: Contact
  url: https://www.bettertrucks.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bettertrucks.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bettertrucks.com/terms-conditions/
- group: commercial
  href: https://artifacts.apis.io/bettertrucks/terms/bettertrucks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bettertrucks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bettertrucks/privacy/bettertrucks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bettertrucks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bettertrucks/eligibility/bettertrucks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bettertrucks-eligibility.yml
coverage:
  detail: Docs are served as JavaScript‑rendered pages, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://www.bettertrucks.com/resource-center
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-28'
description: Better Trucks is a regional, last‑mile delivery platform that provides rapid residential parcel delivery for shippers, carriers, freight operators and drivers. The company leverages technology to minimize stops, improve efficiency, and offer same‑day, next‑day, two‑day, and two‑hour delivery options. Founded in 2019, Better Trucks serves retailers seeking to meet rising consumer expectations for fast, reliable shipping across the United States.
layout: provider
modified: '2026-09-28'
name: Bettertrucks
nav: Providers
network: true
overview: 'Bettertrucks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Delivery, Transportation, Technology, and Company.


  Bettertrucks'' developer surface includes engineering blog, documentation, getting-started guide, support, and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 19.0
  previous_composite: 18.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bettertrucks/bettertrucks-2026-10-11T102025.png
security:
- kind: domain-security
  name: Bettertrucks Domain Security
  slug: bettertrucks-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: bettertrucks
tags:
- Logistics
- Delivery
- Transportation
- Technology
- Company
website: https://www.bettertrucks.com
---
