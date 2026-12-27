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
  url: https://leflair.com/
- group: company
  title: ''
  type: Blog
  url: https://leflair.com/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://leflair.com/account/register
- group: start
  title: ''
  type: Login
  url: https://leflair.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leflair.com/pages/cac-dieu-khoan-su-dung
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leflair.com/pages/bao-mat-rieng-tu
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/leflair
- group: auth
  href: https://artifacts.apis.io/leflair/security/leflair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leflair-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/leflair/llms/leflair-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leflair-llms.txt
- group: commercial
  href: https://artifacts.apis.io/leflair/terms/leflair-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/leflair-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/leflair/privacy/leflair-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/leflair-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/leflair/eligibility/leflair-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/leflair-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/leflair/data-license/leflair-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/leflair-data-license.yml
created: '2026-07-17'
description: 'Leflair is a Vietnamese online retail brand selling discounted authentic international brands across fashion and accessories, beauty and health, home and lifestyle, and children''s products. Its own terms of service describe it as Vietnam''s first members-only flash-sale platform, running daily promotional events on branded goods. The live storefront at leflair.com is operated by Cong ty TNHH Sopa Technology of Ho Chi Minh City on the Haravan commerce platform, and is supported by a Vietnamese-language editorial blog, an account/sign-in surface, and published terms, privacy, payment-security, shipping, and tax policy pages. Leflair is a consumer retail brand: as of this enrichment pass it publishes no developer portal, public API, SDK, or machine-readable API definition, and its historical leflair.vn domain no longer serves the storefront. Surfaced in the API Evangelist network as a 500 Global portfolio company.'
image: https://file.hstatic.net/200000900543/file/logo_lf.png
layout: provider
modified: '2026-07-19'
name: Leflair
nav: Providers
network: true
overview: 'Leflair is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Vietnam, and Fashion.


  Leflair''s developer surface includes engineering blog, signup flow, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - vietnam
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 13.9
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
screenshot: https://apis.io/screenshots/leflair/leflair-2026-07-25T224826.png
security:
- kind: domain-security
  name: Leflair Domain Security
  slug: leflair-domain-security
  summary_line: TLSv1.3 · HSTS
slug: leflair
tags:
- Company
- E-Commerce
- Retail
- Vietnam
- Fashion
- Beauty
- Flash Sales
- Consumer
website: https://leflair.com/
---
