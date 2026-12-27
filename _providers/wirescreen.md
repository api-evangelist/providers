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
- group: other
  href: https://artifacts.apis.io/wirescreen/hosts/wirescreen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wirescreen-hosts.yml
- group: other
  href: https://artifacts.apis.io/wirescreen/vendors/wirescreen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wirescreen-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wirescreen/security/wirescreen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wirescreen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wirescreen.ai
- group: docs
  title: ''
  type: Documentation
  url: https://wirescreen.ai/about-us
- group: docs
  title: ''
  type: APIReference
  url: https://platform.wirescreen.ai/platform
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wirescreen.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wirescreen.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://wirescreen.ai/press
- group: commercial
  title: ''
  type: Pricing
  url: https://wirescreen.ai/bis-50-rule
- group: commercial
  href: https://artifacts.apis.io/wirescreen/terms/wirescreen-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wirescreen-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wirescreen/privacy/wirescreen-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wirescreen-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wirescreen/eligibility/wirescreen-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wirescreen-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wirescreen/ai-preferences/wirescreen-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wirescreen-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/wirescreen/data-license/wirescreen-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wirescreen-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Docs require login via a password page at https://docs.wirescreen.ai/password?redirect=%2F
  evidence:
  - status: 200
    url: https://docs.wirescreen.ai/password?redirect=%2F
  reason: customer-only-docs
  state: gated
created: '2026-10-29'
description: WireScreen provides intelligence and insight on China’s business landscape, offering risk intelligence, compliance analysis, and detailed corporate network mapping. Their platform aggregates public and proprietary data to uncover hidden ownership, supply chains, and corporate connections, serving national security, defense, export controls, and commercial clients seeking deep China market understanding.
image: https://cdn.prod.website-files.com/64931623777f43bb5c1e709f/6a885ed255f0cb34a3aca3ec_open%20graph%20logo.png
layout: provider
modified: '2026-10-29'
name: WireScreen
nav: Providers
network: true
overview: 'WireScreen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Business, Intelligence, China, and Risk Management.


  WireScreen''s developer surface includes documentation, API reference, engineering blog, pricing, and 11 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.96
  coverage:
    artifact_dirs: 15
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
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/wirescreen/wirescreen-2026-11-03T150204.png
security:
- kind: domain-security
  name: WireScreen Domain Security
  slug: wirescreen-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: wirescreen
tags:
- Company
- Business
- Intelligence
- China
- Risk Management
- Compliance
website: https://www.wirescreen.ai
---
