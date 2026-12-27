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
- group: commercial
  href: https://artifacts.apis.io/juno/plans/juno-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/juno-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/juno/security/juno-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juno-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://juno.co/
- group: company
  title: ''
  type: About
  url: https://juno.co/about-us
- group: operate
  title: ''
  type: Support
  url: https://juno.co/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://juno.co/service-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://juno.co/privacy-policy
- group: agent
  href: https://artifacts.apis.io/juno/llms/juno-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juno-llms.txt
- group: commercial
  href: https://artifacts.apis.io/juno/terms/juno-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/juno-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/juno/privacy/juno-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/juno-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/juno/eligibility/juno-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/juno-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/juno/ai-preferences/juno-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/juno-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/juno/data-license/juno-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/juno-data-license.yml
coverage:
  checked: '2026-08-23'
  detail: Juno Technology, Inc. sells owner's representation and construction-management services plus the physical Juno Mass Timber System kit-of-parts; the entire juno.co sitemap is nine marketing pages with no developer section, and every spec, /.well-known/ and legacy API-subdomain probe missed.
  evidence:
  - status: 200
    url: https://juno.co/sitemap.xml
  - status: 404
    url: https://juno.co/openapi.json
  - status: 404
    url: https://juno.co/.well-known/api-catalog
  - status: 404
    url: https://juno.co/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-08-23'
description: 'Juno (juno.co), operated by Juno Technology, Inc., is a San Francisco-based owner''s representation, development-consulting and construction-management firm for prefabricated, modular and mass-timber multifamily development, working with developers from site feasibility and entitlement through delivery across North America. Juno owns the rights to the Juno Mass Timber System, a field-tested kit-of-parts building system of roughly 33 components configurable into 25+ unit types, proven on the 24-unit Juno East Austin project at 400 Comal St, Austin TX. The current company is the 2024 relaunch ("Juno 2.0") of the venture-funded Juno / Juno Residential founded in 2019 by Jonathan Scherr, BJ Siegel and Chester Chipperfield, which raised roughly $32M from Comcast Ventures, Khosla Ventures and RET Ventures before running out of money; the relaunched firm is led by co-founders Emily Mills Marineau and Jen Canchola. Juno sells professional services and a physical building system, not
  software: as of this enrichment pass it publishes a marketing site, a mass-timber system page, a contact form, a newsletter signup, terms of service and a privacy policy, and no public API, developer portal, OpenAPI specification, SDK, or machine-readable contract of any kind.'
image: https://cdn.prod.website-files.com/63bb9ddf47dd2f148dc336e3/63bba701e91f6644c348de9c_j-icon-256.png
layout: provider
modified: '2026-08-23'
name: Juno
nav: Providers
network: true
overview: 'Juno is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Management, Real Estate, and Multifamily.


  Juno''s developer surface includes support and 12 more developer resources.'
plans:
- name: Juno Plans Pricing
  plan_count: 0
  slug: juno-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.15
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.2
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
screenshot: https://apis.io/screenshots/juno/juno-2026-09-02T145959.png
security:
- kind: domain-security
  name: Juno Domain Security
  slug: juno-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: juno
tags:
- Company
- Construction
- Construction Management
- Real Estate
- Multifamily
- Prefabrication
- Modular Construction
- Mass Timber
- PropTech
- Owner's Representation
- Sustainability
- Professional Services
website: https://juno.co/
---
