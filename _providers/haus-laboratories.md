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
    agentic_commerce: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/haus-laboratories/security/haus-laboratories-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/haus-laboratories-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hauslabs.com/
- group: operate
  title: ''
  type: Support
  url: https://www.hauslabs.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hauslabs.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hauslabs.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/haus-laboratories/terms/haus-laboratories-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/haus-laboratories-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/haus-laboratories/privacy/haus-laboratories-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/haus-laboratories-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/haus-laboratories/eligibility/haus-laboratories-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/haus-laboratories-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/haus-laboratories/ai-preferences/haus-laboratories-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/haus-laboratories-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/haus-laboratories/data-license/haus-laboratories-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/haus-laboratories-data-license.yml
created: '2026-07-17'
description: Haus Labs by Lady Gaga (formerly Haus Laboratories) is an American clean-beauty cosmetics brand founded by Lady Gaga. It first launched in September 2019 and relaunched in June 2022 with Sephora as its exclusive retail partner. The brand makes skincare-infused, high-performance color cosmetics and makeup — including its Triclone Skin Tech Foundation plus lip, eye, and complexion products — that are always vegan and cruelty-free. It sells direct-to-consumer through hauslabs.com and through Sephora. Haus Labs is a consumer packaged goods / beauty company with no public developer API; this profile is maintained in the API Evangelist network as a company record surfaced from the Lightspeed Venture Partners portfolio.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/haus-laboratories.png
layout: provider
modified: '2026-07-19'
name: Haus Laboratories
nav: Providers
network: true
overview: 'Haus Laboratories is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beauty, Cosmetics, Consumer Packaged Goods, and Retail.


  Haus Laboratories'' developer surface includes support and 9 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/haus-laboratories/haus-laboratories-2026-08-07T170005.png
security:
- kind: domain-security
  name: Haus Laboratories Domain Security
  slug: haus-laboratories-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: haus-laboratories
tags:
- Company
- Beauty
- Cosmetics
- Consumer Packaged Goods
- Retail
- E-Commerce
- Direct to Consumer
- Skincare
website: https://www.hauslabs.com/
---
