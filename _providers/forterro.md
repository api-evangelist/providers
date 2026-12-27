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
  href: https://artifacts.apis.io/forterro/security/forterro-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forterro-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.forterro.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/forterro/security/forterro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forterro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.forterro.com/en
- group: company
  title: ''
  type: About
  url: https://www.forterro.com/en/company/about
- group: other
  title: ''
  type: Products
  url: https://www.forterro.com/en/products
- group: other
  title: ''
  type: Software
  url: https://www.forterro.com/en/software
- group: operate
  title: ''
  type: Support
  url: https://www.forterro.com/en/services/support
- group: company
  title: ''
  type: Blog
  url: https://www.forterro.com/en/blog
- group: company
  title: ''
  type: News
  url: https://www.forterro.com/en/company/news-media
- group: company
  title: ''
  type: Careers
  url: https://www.forterro.com/en/company/careers
- group: other
  title: ''
  type: Team
  url: https://www.forterro.com/en/company/leadership
- group: operate
  title: ''
  type: Contact
  url: https://www.forterro.com/en/company/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.forterro.com/en/company/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.forterro.com/en/company/terms-of-use
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/forterro
- group: agent
  href: https://artifacts.apis.io/forterro/well-known/forterro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forterro-well-known.yml
- group: auth
  href: https://artifacts.apis.io/forterro/well-known/forterro-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/forterro-security.txt
- group: agent
  href: https://artifacts.apis.io/forterro/llms/forterro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forterro-llms.txt
- group: commercial
  href: https://artifacts.apis.io/forterro/terms/forterro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forterro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forterro/privacy/forterro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forterro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forterro/eligibility/forterro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forterro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/forterro/ai-preferences/forterro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/forterro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/forterro/data-license/forterro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/forterro-data-license.yml
created: '2026-07-17'
description: Forterro is a pan-European industrial software company, founded in 2012 and headquartered in London, that provides enterprise resource planning (ERP) and specialised business software to the industrial mid-market. Built through a series of acquisitions, Forterro operates a portfolio of regional and vertical ERP brands - including Abas, Jeeves, Garp, Proconcept, Sylob, Silog, Myfactory, Orderwise, Clipper, 123Insight, BPSC, Helios, Proffix, Prodaso and its cloud-native Fortee product - alongside best-in-class point solutions such as warehouse management (WMS), point of sale (POS), material requirements planning (MRP) and business intelligence. The company serves more than 13,000 industrial businesses across manufacturing, warehousing, wholesale and retail from 40+ offices worldwide.
image: https://www.forterro.com/sites/forterro/forterro-logo-white.svg
layout: provider
modified: '2026-07-19'
name: Forterro
nav: Providers
network: true
overview: 'Forterro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, ERP, Industrial Software, Manufacturing, and Warehouse Management.


  Forterro''s developer surface includes support, engineering blog, product news, and 21 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 14.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.3
  coverage:
    artifact_dirs: 12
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
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forterro/forterro-2026-07-25T215009.png
security:
- kind: domain-security
  name: Forterro Domain Security
  slug: forterro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Forterro Vulnerability Disclosure
  slug: forterro-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: forterro
tags:
- Company
- ERP
- Industrial Software
- Manufacturing
- Warehouse Management
- Business Intelligence
- Supply Chain
website: https://www.forterro.com/en
---
