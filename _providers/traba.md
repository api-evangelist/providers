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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/traba/security/traba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/traba-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://traba.work
- group: company
  title: ''
  type: Blog
  url: https://traba.work/blog
- group: operate
  title: ''
  type: Support
  url: https://help.traba.work/
- group: start
  title: ''
  type: Login
  url: https://app.traba.work/login
- group: operate
  title: ''
  type: Contact
  url: https://traba.work/contact
- group: company
  title: ''
  type: Careers
  url: https://jobs.traba.work
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://traba.work/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://traba.work/terms-of-use
- group: auth
  href: https://artifacts.apis.io/traba/security/traba-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/traba-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://app.drata.com/trust/8764b93f-6186-4f43-b1e0-7f1d8ce9a053
- group: agent
  href: https://artifacts.apis.io/traba/llms/traba-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/traba-llms.txt
- group: agent
  href: https://artifacts.apis.io/traba/well-known/traba-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/traba-well-known.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/traba-work
- group: commercial
  href: https://artifacts.apis.io/traba/terms/traba-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/traba-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/traba/privacy/traba-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/traba-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/traba/eligibility/traba-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/traba-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/traba/ai-preferences/traba-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/traba-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/traba/data-license/traba-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/traba-data-license.yml
created: '2026-07-17'
description: Traba is a New York City-based staffing marketplace and AI operating layer for the industrial supply chain, founded in 2021 and backed by Founders Fund. Traba connects vetted, high-reliability light-industrial workers with production plants, warehouses, and distribution centers, and pairs that staffing marketplace with Neo, an AI intelligence layer that unifies live operational data across WMS, ERP, HRIS, TMS, and payroll systems, surfaces root causes, and automates approved supply chain workflows. Traba publishes no public developer API.
image: https://framerusercontent.com/images/Vf0LERZm0wo9jb84EtG1RLPOQE.png
layout: provider
modified: '2026-07-21'
name: Traba
nav: Providers
network: true
overview: 'Traba is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Staffing, Workforce, and Supply Chain.


  Traba''s developer surface includes engineering blog, support, and 17 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 18.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 17.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/traba/traba-2026-09-02T164014.png
security:
- kind: domain-security
  name: Traba Domain Security
  slug: traba-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Traba Trust Center
  slug: traba-trust-center
  summary_line: trust center published
slug: traba
tags:
- Company
- Marketplace
- Staffing
- Workforce
- Supply Chain
- Logistics
- Warehouse
- Artificial Intelligence
website: https://traba.work
---
