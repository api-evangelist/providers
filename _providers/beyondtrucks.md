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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/beyondtrucks/hosts/beyondtrucks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beyondtrucks-hosts.yml
- group: other
  href: https://artifacts.apis.io/beyondtrucks/vendors/beyondtrucks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beyondtrucks-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.beyondtrucks.com/press/news
- group: auth
  href: https://artifacts.apis.io/beyondtrucks/security/beyondtrucks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyondtrucks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.beyondtrucks.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://go.beyondtrucks.com
- group: docs
  title: ''
  type: Documentation
  url: https://go.beyondtrucks.com
- group: operate
  title: ''
  type: Support
  url: https://www.beyondtrucks.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.beyondtrucks.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beyondtrucks.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beyondtrucks.com/privacy
- group: commercial
  href: https://artifacts.apis.io/beyondtrucks/terms/beyondtrucks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beyondtrucks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beyondtrucks/privacy/beyondtrucks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beyondtrucks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beyondtrucks/eligibility/beyondtrucks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beyondtrucks-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beyondtrucks/ai-preferences/beyondtrucks-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beyondtrucks-ai-preferences.yml
coverage:
  checked: '2026-09-28'
  detail: Developer portal at https://go.beyondtrucks.com returns HTML shell with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://go.beyondtrucks.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-28'
description: BeyondTrucks provides AI‑powered transportation management software for mission‑critical fleets. Their platform automates order ingestion, dispatch planning, finance, and analytics, leveraging generative AI to create dynamic rate logic and real‑time optimization. Serving industries from petroleum to food‑and‑beverage, BeyondTrucks helps fleets reduce manual errors, improve utilization, and accelerate order processing with intelligent automation and predictive notifications.
image: https://framerusercontent.com/assets/vntdfcQnIVZRLCmoBy5AwddI.png
layout: provider
modified: '2026-09-28'
name: BeyondTrucks
nav: Providers
network: true
overview: 'BeyondTrucks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transportation, Artificial Intelligence, Logistics, and Fleet Management.


  BeyondTrucks'' developer surface includes documentation, support, engineering blog, and 12 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.17
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beyondtrucks/beyondtrucks-2026-10-11T102058.png
security:
- kind: domain-security
  name: BeyondTrucks Domain Security
  slug: beyondtrucks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beyondtrucks
tags:
- Company
- Transportation
- Artificial Intelligence
- Logistics
- Fleet Management
website: https://www.beyondtrucks.com
---
