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
- group: company
  title: ''
  type: Website
  url: https://ejen2u.com
- group: start
  title: ''
  type: Login
  url: https://ejen2u.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ejen2u.com/terms-of-use-privacy-policy/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ejen2u.com/terms-of-use-privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://ejen2u.com/contact-us/
- group: auth
  href: https://artifacts.apis.io/ejen2u/security/ejen2u-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ejen2u-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ejen2u/terms/ejen2u-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ejen2u-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ejen2u/privacy/ejen2u-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ejen2u-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ejen2u/eligibility/ejen2u-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ejen2u-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ejen2u/ai-preferences/ejen2u-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ejen2u-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ejen2u/data-license/ejen2u-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ejen2u-data-license.yml
created: '2026-07-17'
description: Ejen2u is a Malaysian reseller and agent-management technology company that operates one of the country's largest cloud-based reseller ecosystems for MSME brand owners, stockists, agents, dropshippers, and affiliates. Its platform spans EjenGO, a digital reseller and stockist management system; WEMAP, an entrepreneurial education program; and EjenVenture, custom reseller-network solutions for corporate brands, alongside fintech and logistics integrations (Pos Laju, Boost, Curlec, Delyva, J&T). Founded in 2019 and headquartered in Seri Kembangan, Ejen2u is backed by 500 Global, Gobi Partners, and Artem Ventures, and has facilitated hundreds of millions of ringgit in reseller commerce across a network of hundreds of thousands of agents. It exposes no public developer API today; this profile is an API Evangelist network entry enriched from public sources.
image: https://ejen2u.com/wp-content/uploads/2024/03/featuresicon.png
layout: provider
modified: '2026-07-19'
name: Ejen2u
nav: Providers
network: true
overview: 'Ejen2u is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reseller Management, Agent Management, E-Commerce, and Software-as-a-Service.


  Ejen2u''s developer surface includes support and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 15.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.01
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - malaysia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 14.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ejen2u/ejen2u-2026-08-07T164834.png
security:
- kind: domain-security
  name: Ejen2u Domain Security
  slug: ejen2u-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ejen2u
tags:
- Company
- Reseller Management
- Agent Management
- E-Commerce
- Software-as-a-Service
- Fintech
- Logistics
- MSME
- Malaysia
website: https://ejen2u.com
---
