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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/bosie/llms/bosie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bosie-llms.txt
- group: agent
  href: https://artifacts.apis.io/bosie/well-known/bosie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bosie-well-known.yml
- group: other
  href: https://artifacts.apis.io/bosie/hosts/bosie-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bosie-hosts.yml
- group: other
  href: https://artifacts.apis.io/bosie/vendors/bosie-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bosie-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bosie.co/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bosie.co/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://bosie.co/blogs/news
- group: auth
  href: https://artifacts.apis.io/bosie/security/bosie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bosie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bosie.co
- group: commercial
  href: https://artifacts.apis.io/bosie/terms/bosie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bosie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bosie/privacy/bosie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bosie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bosie/eligibility/bosie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bosie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bosie/ai-preferences/bosie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bosie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bosie/data-license/bosie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bosie-data-license.yml
coverage:
  checked: '2026-10-02'
  detail: Bosie is an e‑commerce knitwear retailer using Shopify, and no Bosie‑owned API contracts were found.
  evidence:
  - status: 200
    url: https://bosie.co
  reason: not-a-software-company
  state: none
created: '2026-10-02'
description: Bosie Knitwear is a Scottish apparel brand offering handcrafted wool garments, including sweaters, cardigans, and accessories. The company operates an e‑commerce site at bosie.co, shipping internationally and showcasing collections such as Shetland, Chunky Fishermen, and Cashmere. It emphasizes heritage, quality materials, and sustainable production.
layout: provider
modified: '2026-10-02'
name: Bosie
nav: Providers
network: true
overview: Bosie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Knitwear, Apparel, E-Commerce, and Scotland.
random_paper: 10
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.1
  provenance: null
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
screenshot: https://apis.io/screenshots/bosie/bosie-2026-11-03T122323.png
security:
- kind: domain-security
  name: Bosie Domain Security
  slug: bosie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bosie
tags:
- Company
- Knitwear
- Apparel
- E-Commerce
- Scotland
website: https://bosie.co
---
