---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
  href: https://artifacts.apis.io/buildcheck/plans/buildcheck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buildcheck-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/buildcheck/security/buildcheck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildcheck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buildcheck.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://buildcheck.com/#priser
- group: start
  title: ''
  type: SignUp
  url: https://app.buildcheck.com/login?mode=register
- group: start
  title: ''
  type: Login
  url: https://app.buildcheck.com/
created: '2026-07-17'
description: Buildcheck is a Sweden-based cloud software platform that simplifies self-inspections and quality checklists for construction and infrastructure projects. The service uses AI to automatically generate project-specific inspection and control plans from uploaded building documents, then lets field teams document work on a mobile app with photo capture and digital signatures, share progress with clients through shareable links, and export organized PDF reports. It offers company-branded templates, role-based access, SSO and other enterprise features. Buildcheck was founded by Anders Jacobson (previously Next One Technology) and Johnny Wulcan (founder of Byggplanen). It is surfaced in the API Evangelist network as a company profile; no public developer API or API documentation has been found on its site as of this enrichment pass.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/buildcheck.png
layout: provider
modified: '2026-07-18'
name: Buildcheck
nav: Providers
network: true
overview: 'Buildcheck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Technology, Inspection, and Quality Assurance.


  Buildcheck''s developer surface includes pricing, signup flow, and 4 more developer resources.'
plans:
- name: Buildcheck Plans Pricing
  plan_count: 2
  slug: buildcheck-plans-pricing
random_paper: 38
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 15.1
      score: 1.7
      weight: 0.15
    base: 11.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.19
  coverage:
    artifact_dirs: 4
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buildcheck/buildcheck-2026-07-25T204045.png
security:
- kind: domain-security
  name: Buildcheck Domain Security
  slug: buildcheck-domain-security
  summary_line: DNSSEC
slug: buildcheck
tags:
- Company
- Construction
- Construction Technology
- Inspection
- Quality Assurance
- Field Service Management
- Checklists
- Software-as-a-Service
- Artificial Intelligence
- Sweden
website: https://buildcheck.com/
---
