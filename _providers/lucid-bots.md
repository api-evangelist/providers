---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    consent_identity: false
    delegated_identity: served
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Lucid Bots' Sherpa Launch Kit and related services as described on the pricing page.
  name: Lucid Bots API
  slug: lucid-bots-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lucid-bots/plans/lucid-bots-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lucid-bots-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/lucid-bots/llms/lucid-bots-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lucid-bots-llms.txt
- group: agent
  href: https://artifacts.apis.io/lucid-bots/well-known/lucid-bots-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lucid-bots-well-known.yml
- group: other
  href: https://artifacts.apis.io/lucid-bots/hosts/lucid-bots-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lucid-bots-hosts.yml
- group: other
  href: https://artifacts.apis.io/lucid-bots/vendors/lucid-bots-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lucid-bots-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.lucidbots.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lucidbots.com/sherpa-system
- group: auth
  href: https://artifacts.apis.io/lucid-bots/security/lucid-bots-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lucid-bots-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lucidbots.com/
- group: company
  title: ''
  type: Blog
  url: https://www.lucidbots.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lucidbots.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.lucidbots.com/terms-of-use
- group: commercial
  title: ''
  type: TermsAndConditions
  url: https://www.lucidbots.com/terms-and-conditions
- group: operate
  title: ''
  type: Contact
  url: https://www.lucidbots.com/contact
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://knowledge.lucidbots.com/mcp
  - status: 200
    url: https://www.lucidbots.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: Lucid Bots is a Charlotte‑based robotics company that designs and manufactures commercial cleaning drones for exterior building maintenance. Their Sherpa drone platform automates window washing, soft‑washing and surface treatment tasks, reducing risk, labor costs and environmental impact. The company serves cleaning professionals, facilities teams and entrepreneurs across the United States and internationally, offering hardware, payloads, training and support services.
image: https://cdn.prod.website-files.com/686d25226fc10a1821f7b2d7/68770db3d7710227592b47b8_lb_25_web_assets_og_home_1x.webp
layout: provider
modified: '2026-12-06'
name: Lucid Bots
nav: Providers
network: true
overview: 'Lucid Bots is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Robotics, Drones, Cleaning, Automation, and Software-as-a-Service.


  Lucid Bots'' developer surface includes pricing, getting-started guide, engineering blog, and 11 more developer resources.'
plans:
- name: Lucid Bots Plans Pricing
  plan_count: 2
  slug: lucid-bots-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 17.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.77
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lucid-bots/lucid-bots-2026-12-08T225456.png
security:
- kind: domain-security
  name: Lucid Bots Domain Security
  slug: lucid-bots-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lucid-bots
tags:
- Robotics
- Drones
- Cleaning
- Automation
- Software-as-a-Service
website: https://www.lucidbots.com/
---
