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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.cnc24.com
- group: company
  title: ''
  type: Blog
  url: https://www.cnc24.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.cnc24.com/contact/
- group: start
  title: ''
  type: Login
  url: https://www.cnc24.com/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cnc24.com/gtc/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cnc24.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/cnc24/security/cnc24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cnc24-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cnc24/terms/cnc24-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cnc24-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cnc24/privacy/cnc24-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cnc24-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cnc24/eligibility/cnc24-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cnc24-eligibility.yml
created: '2026-07-17'
description: CNC24 is a German online manufacturing platform for ordering custom CNC parts and precision components. Customers upload CAD files (STEP, STP, DWG, DXF, PDF and 3D data) and receive a binding quote within 48 hours, with production routed through a vetted network of 500+ manufacturers across 21 countries and roughly 5,500 machines. An AI-powered matching algorithm assigns each request to partners with the right expertise and production environment. Supported processes include CNC milling, turning, laser and waterjet cutting, sheet metal bending, punching, EDM, 3D printing, injection molding and die casting, serving aerospace, automotive, medical, robotics, construction and energy customers. The platform runs a fully digital workflow from quoting to delivery with order tracking, ISO 9001:2015 quality assurance, AES-256 encryption and anonymized drawings shared with partners. CNC24 is a Seedcamp portfolio company. No public developer API, SDKs or API documentation are published.
image: https://www.cnc24.com/wp-content/uploads/2022/04/cnc24-logo.svg
layout: provider
modified: '2026-07-18'
name: CNC24
nav: Providers
network: true
overview: 'CNC24 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, CNC Machining, On-Demand Manufacturing, and Custom Parts.


  CNC24''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.78
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 13.8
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
screenshot: https://apis.io/screenshots/cnc24/cnc24-2026-07-25T205800.png
security:
- kind: domain-security
  name: CNC24 Domain Security
  slug: cnc24-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cnc24
tags:
- Company
- Manufacturing
- CNC Machining
- On-Demand Manufacturing
- Custom Parts
- Procurement
- Supply Chain
- Prototyping
- Germany
website: https://www.cnc24.com
---
