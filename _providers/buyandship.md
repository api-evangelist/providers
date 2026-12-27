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
- description: Buyandship provides parcel forwarding services; the developer portal documents pricing and shipping APIs but no machine‑readable contract was found.
  name: Buyandship API
  slug: buyandship-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/buyandship/well-known/buyandship-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/buyandship-help-security.txt
- group: agent
  href: https://artifacts.apis.io/buyandship/well-known/buyandship-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buyandship-well-known.yml
- group: other
  href: https://artifacts.apis.io/buyandship/hosts/buyandship-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buyandship-hosts.yml
- group: other
  href: https://artifacts.apis.io/buyandship/vendors/buyandship-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buyandship-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.buyandship.today/hc/zh-TW/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.buyandship.today/shipping/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.buyandship.today/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.buyandship.today/en/blog/2026-onboarding-shipping/
- group: auth
  href: https://artifacts.apis.io/buyandship/security/buyandship-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buyandship-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.buyandship.today
- group: docs
  title: ''
  type: Documentation
  url: https://www.buyandship.today/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buyandship.today/en/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buyandship.today/en/terms/
- group: commercial
  href: https://artifacts.apis.io/buyandship/terms/buyandship-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buyandship-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buyandship/privacy/buyandship-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buyandship-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buyandship/eligibility/buyandship-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buyandship-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/buyandship/ai-preferences/buyandship-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/buyandship-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/buyandship/data-license/buyandship-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buyandship-data-license.yml
coverage:
  checked: '2026-10-06'
  detail: Developer portal pages list pricing APIs but no OpenAPI or other machine‑readable contract is available.
  evidence:
  - status: 200
    url: https://www.buyandship.today/shipping/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-06'
description: Buyandship is a parcel forwarding and global shopping service based in Hong Kong. It allows users to shop from international retailers, consolidates shipments from over 10 countries, and provides affordable shipping, protection plans, and a user-friendly platform with mobile apps. The service supports major marketplaces like eBay, Mercari, and JDirectItems, offering price monitoring, coupons, and a help center for customers worldwide.
image: https://www.buyandship.today/contents/uploads/2015/10/bns1.png
layout: provider
modified: '2026-10-06'
name: Buyandship
nav: Providers
network: true
overview: 'Buyandship is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Parcel Forwarding, Global Shopping, Hong Kong, and E-Commerce.


  Buyandship''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 13 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 21.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.54
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 21.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Buyandship Domain Security
  slug: buyandship-domain-security
  summary_line: TLSv1.3 · DMARC
slug: buyandship
tags:
- Company
- Parcel Forwarding
- Global Shopping
- Hong Kong
- E-Commerce
website: https://www.buyandship.today
---
