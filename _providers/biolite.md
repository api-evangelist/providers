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
    agentic_commerce: platform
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
  score: 19.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Biolite exposes a GraphQL API via Shopify storefront, but ownership could not be verified.
  name: Biolite API
  slug: biolite-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/biolite/llms/biolite-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/biolite-llms.txt
- group: agent
  href: https://artifacts.apis.io/biolite/well-known/biolite-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/biolite-well-known.yml
- group: other
  href: https://artifacts.apis.io/biolite/hosts/biolite-hosts.yml
  title: ''
  type: Hosts
  url: hosts/biolite-hosts.yml
- group: other
  href: https://artifacts.apis.io/biolite/vendors/biolite-vendors.yml
  title: ''
  type: Vendors
  url: vendors/biolite-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bioliteenergy.com/pages/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.bioliteenergy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bioliteenergy.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.bioliteenergy.com/blogs/press
- group: company
  title: ''
  type: Blog
  url: https://blog.bioliteenergy.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.bioliteenergy.com/
- group: auth
  href: https://artifacts.apis.io/biolite/security/biolite-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/biolite-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bioliteenergy.com
- group: commercial
  href: https://artifacts.apis.io/biolite/terms/biolite-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/biolite-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/biolite/privacy/biolite-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/biolite-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/biolite/eligibility/biolite-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/biolite-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/biolite/ai-preferences/biolite-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/biolite-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/biolite/data-license/biolite-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/biolite-data-license.yml
created: '2026-09-28'
description: BioLite is a New York City‑based startup that creates off‑grid energy products for outdoor recreation and emerging markets. Founded in 2006, it designs wood‑burning stoves that generate electricity via thermoelectric technology, along with solar lighting, portable power stations, and rechargeable lanterns. The company’s mission is to bring clean, reliable energy to people everywhere, supporting sustainable living and empowering communities.
image: http://www.bioliteenergy.com/cdn/shop/files/BIoLite_Logo_Black_c027a27d-d0b2-4079-a551-5f23685e5da9_1200x628_pad_f5f5f5.png?v=1688072811
layout: provider
modified: '2026-09-28'
name: Biolite
nav: Providers
network: true
overview: 'Biolite is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Lighting, Portable Power, Cooking, Outdoor Gear, and Home Backup.


  Biolite''s developer surface includes support, engineering blog, documentation, and 14 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 16.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/biolite/biolite-2026-10-11T102317.png
security:
- kind: domain-security
  name: Biolite Domain Security
  slug: biolite-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: biolite
tags:
- Lighting
- Portable Power
- Cooking
- Outdoor Gear
- Home Backup
website: https://www.bioliteenergy.com
---
