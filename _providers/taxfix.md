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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://taxfix.de/
- group: commercial
  title: ''
  type: Pricing
  url: https://taxfix.de/kosten/
- group: company
  title: ''
  type: Blog
  url: https://taxfix.de/ratgeber/
- group: operate
  title: ''
  type: Support
  url: https://support.taxfix.de/hc/de
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taxfix.de/datenschutz/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taxfix.de/agb/
- group: auth
  href: https://artifacts.apis.io/taxfix/security/taxfix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxfix-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/taxfix/terms/taxfix-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/taxfix-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/taxfix/privacy/taxfix-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/taxfix-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/taxfix/eligibility/taxfix-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/taxfix-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/taxfix/ai-preferences/taxfix-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/taxfix-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/taxfix/data-license/taxfix-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/taxfix-data-license.yml
created: '2026-07-17'
description: Taxfix is a Berlin-based fintech that lets individuals and self-employed people in Germany prepare and file their annual income tax return from a mobile app or web browser. Users either answer a guided set of roughly 70 questions to self-file (Taxfix Basic) or hand the return to an independent tax expert via the Expert Service, with data transmitted to the tax authority over the official ELSTER interface. The company reports more than 10 million tax returns filed and over 5 billion euros in refunds. Taxfix is a consumer (B2C) product and does not publish a public developer API, developer portal, or API documentation; this profile captures its public identity and domain-security posture. Backed by Creandum, Index Ventures and Speedinvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taxfix.png
layout: provider
modified: '2026-07-21'
name: Taxfix
nav: Providers
network: true
overview: 'Taxfix is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Tax, Tax Filing, and Personal Finance.


  Taxfix''s developer surface includes pricing, engineering blog, support, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.64
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.6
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
screenshot: https://apis.io/screenshots/taxfix/taxfix-2026-10-11T193317.png
security:
- kind: domain-security
  name: Taxfix Domain Security
  slug: taxfix-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taxfix
tags:
- Company
- Fintech
- Tax
- Tax Filing
- Personal Finance
- Germany
- Mobile
website: https://taxfix.de/
---
