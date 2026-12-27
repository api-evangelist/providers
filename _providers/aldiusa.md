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
  href: https://artifacts.apis.io/aldiusa/well-known/aldiusa-info-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aldiusa-info-security.txt
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/instacart
- group: auth
  href: https://artifacts.apis.io/aldiusa/well-known/aldiusa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aldiusa-security.txt
- group: agent
  href: https://artifacts.apis.io/aldiusa/well-known/aldiusa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aldiusa-well-known.yml
- group: other
  href: https://artifacts.apis.io/aldiusa/hosts/aldiusa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aldiusa-hosts.yml
- group: other
  href: https://artifacts.apis.io/aldiusa/vendors/aldiusa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aldiusa-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aldi.us/store/aldi/pages/terms-of-use
- group: commercial
  title: ''
  type: Pricing
  url: https://www.aldi.us/store/aldi/pages/price-drops
- group: company
  title: ''
  type: Newsroom
  url: https://corporate.aldi.us/newsroom/product-recalls/
- group: docs
  title: ''
  type: Documentation
  url: https://help.aldi.us/
- group: auth
  href: https://artifacts.apis.io/aldiusa/security/aldiusa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aldiusa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aldiusa/security/aldiusa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aldiusa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aldi.us
- group: commercial
  href: https://artifacts.apis.io/aldiusa/terms/aldiusa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aldiusa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aldiusa/eligibility/aldiusa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aldiusa-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aldiusa/ai-preferences/aldiusa-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aldiusa-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aldiusa/data-license/aldiusa-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aldiusa-data-license.yml
created: '2026-09-24'
description: Aldi USA operates a network of grocery stores across the United States, offering a limited‑assortment model focused on high‑quality private‑label products at everyday low prices. The company emphasizes simplicity, efficiency, and value, providing both in‑store shopping and online ordering for pickup and delivery through its website. Aldi USA is part of the global Aldi group, known for its cost‑effective retail approach and commitment to sustainability.
layout: provider
modified: '2026-09-24'
name: Aldiusa
nav: Providers
network: true
overview: 'Aldiusa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Grocery, Retail, E-Commerce, Low‑price, and Sustainability.


  Aldiusa''s developer surface includes pricing, documentation, and 15 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 14.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 16.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aldiusa/aldiusa-2026-10-11T093601.png
security:
- kind: domain-security
  name: Aldiusa Domain Security
  slug: aldiusa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Aldiusa Vulnerability Disclosure
  slug: aldiusa-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: aldiusa
tags:
- Grocery
- Retail
- E-Commerce
- Low‑price
- Sustainability
website: https://www.aldi.us
---
