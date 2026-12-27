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
  url: https://between.us
- group: company
  title: ''
  type: Website
  url: https://www.tadatada.com
- group: company
  title: ''
  type: Blog
  url: https://www.tadatada.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.between.us/hc/en
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/VCNC
- group: commercial
  title: ''
  type: TermsOfService
  url: https://between.us/policy/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://between.us/policy/privacy
- group: build
  href: https://artifacts.apis.io/vcnc/packages/vcnc-packages.yml
  title: ''
  type: Packages
  url: packages/vcnc-packages.yml
- group: agent
  href: https://artifacts.apis.io/vcnc/llms/vcnc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vcnc-llms.txt
- group: auth
  href: https://artifacts.apis.io/vcnc/security/vcnc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vcnc-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/vcnc/terms/vcnc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vcnc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vcnc/privacy/vcnc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vcnc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vcnc/eligibility/vcnc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vcnc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vcnc/ai-preferences/vcnc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vcnc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vcnc/data-license/vcnc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vcnc-data-license.yml
created: '2026-07-17'
description: VCNC is a South Korean mobile technology company behind Between, a private messaging and photo-sharing app for couples, and TADA, a ride-hailing and mobility service operating in Korea. A 500 Global portfolio company, VCNC maintains an open source presence on GitHub, including Haeinsa, a multi-row transaction library for HBase published on Maven Central. The company does not currently publish a public developer API, developer portal, or API client SDKs.
image: https://between.us/static/img/between-meta-img.jpg
layout: provider
modified: '2026-07-21'
name: VCNC
nav: Providers
network: true
overview: 'VCNC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobility, Ride Hailing, Messaging, and Social.


  VCNC''s developer surface includes engineering blog, support, and 13 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.95
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-korea
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 13.0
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
screenshot: https://apis.io/screenshots/vcnc/vcnc-2026-09-02T165530.png
security:
- kind: domain-security
  name: VCNC Domain Security
  slug: vcnc-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: vcnc
tags:
- Company
- Mobility
- Ride Hailing
- Messaging
- Social
- Consumer App
- South Korea
website: https://between.us
---
