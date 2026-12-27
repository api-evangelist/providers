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
  type: Blog
  url: https://kennek.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://kennek.io/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/kennek/security/kennek-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kennek-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kennek.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kennek.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kennek.io/terms-of-use
- group: operate
  title: ''
  type: Support
  url: mailto:hello@kennek.io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kennek
- group: commercial
  href: https://artifacts.apis.io/kennek/terms/kennek-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kennek-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kennek/privacy/kennek-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kennek-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kennek/eligibility/kennek-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kennek-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kennek/ai-preferences/kennek-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kennek-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kennek/data-license/kennek-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kennek-data-license.yml
created: '2026-07-17'
description: Kennek (Kennek Solutions Ltd) is a UK-based fintech providing all-in-one loan management software built for specialist bridge and development lenders. The platform lets lenders originate, manage, and service loans while monitoring funding lines in one place, automating manual workflows, covenant and eligibility calculations, portfolio risk visibility, and investor reporting so lending teams can scale without adding headcount. Founded by former lenders and backed by HV Capital, Kennek is surfaced in the API Evangelist network as a fintech portfolio-company profile; it publishes a marketing site and legal pages but no public developer portal, API documentation, or SDKs at this time.
image: https://kennek.io/favicon.ico
layout: provider
modified: '2026-10-06'
name: Kennek
nav: Providers
network: true
overview: 'Kennek is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Loan Management, and Loan Servicing.


  Kennek''s developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.5
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.5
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
screenshot: https://apis.io/screenshots/kennek/kennek-2026-07-25T223616.png
security:
- kind: domain-security
  name: Kennek Domain Security
  slug: kennek-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kennek
tags:
- Company
- Fintech
- Lending
- Loan Management
- Loan Servicing
- Loan Origination
- Financial Services
- Software-as-a-Service
website: https://kennek.io
---
