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
- group: auth
  href: https://artifacts.apis.io/tenex/security/tenex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tenex.io
- group: company
  title: ''
  type: Blog
  url: https://resources.tenex.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://tenex.io/dashboard
- group: start
  title: ''
  type: Login
  url: https://tenex.io/dashboard
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tenex.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tenex.io/terms
- group: other
  href: https://artifacts.apis.io/tenex/privacy/tenex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tenex-privacy-policy.yml
created: '2026-07-17'
description: Tenex is a PropTech platform for real estate and hospitality operators across the Gulf Cooperation Council (GCC) region, offering an all-in-one suite that unifies property management, tenant and landlord experience, facility and asset management, real estate accounting, VR for off-plan developments, and a hospitality guest experience app. Trusted across 500+ buildings and communities, it advertises integrations with ZATCA, SAP, Oracle, and Microsoft Dynamics to automate compliance and unify operations. Tenex is backed by 500 Global and the Sanabil 500 MENA Seed Accelerator. As of this enrichment pass no public API, developer portal, or machine-readable API surface is published.
image: https://tenex.io/Tenex_v2/images/tenex-logo.png
layout: provider
modified: '2026-07-21'
name: Tenex
nav: Providers
network: true
overview: 'Tenex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, PropTech, Real Estate, Property Management, and Facility Management.


  Tenex''s developer surface includes engineering blog, signup flow, and 6 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.18
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 11.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tenex/tenex-2026-09-02T163054.png
security:
- kind: domain-security
  name: Tenex Domain Security
  slug: tenex-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: tenex
tags:
- Company
- PropTech
- Real Estate
- Property Management
- Facility Management
- Tenant Experience
- Hospitality
- Accounting
- GCC
- Software-as-a-Service
website: https://tenex.io
---
