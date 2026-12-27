---
access_model:
  confidence: low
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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/lumion/plans/lumion-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lumion-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/lumion/security/lumion-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/lumion-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/lumion/well-known/lumion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lumion-well-known.yml
- group: other
  href: https://artifacts.apis.io/lumion/hosts/lumion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lumion-hosts.yml
- group: other
  href: https://artifacts.apis.io/lumion/vendors/lumion-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lumion-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lumion.com/legal/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.lumion.com/knowledge-base
- group: operate
  title: ''
  type: Roadmap
  url: https://lumion.com/product/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lumion.com/legal/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://lumion.com/news
- group: start
  title: ''
  type: Login
  url: https://lumion.com/login
- group: auth
  href: https://artifacts.apis.io/lumion/security/lumion-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lumion-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lumion/security/lumion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lumion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lumion.com/
coverage:
  checked: '2026-12-15'
  detail: Lumion provides 3D rendering software but does not offer a public developer API.
  evidence:
  - status: 200
    url: https://lumion.com/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Lumion is a Dutch‑based software company that creates real‑time 3D rendering tools for architects, designers and planners. Founded in 1998 in Leiden, Lumion’s flagship product lets users transform 3D models into photorealistic visualizations quickly, with AI‑enhanced features, cloud rendering, and extensive compatibility with CAD/BIM applications. The platform serves professionals across architecture, interior design, landscape architecture and urban planning, offering both desktop and cloud‑based solutions.
image: https://a.storyblok.com/f/180614/1200x630/eb0a9033ab/social_share_landscape.jpg
layout: provider
modified: '2026-12-15'
name: Lumion
nav: Providers
network: true
overview: 'Lumion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, 3D Rendering, Architecture, Visualization, and Software.


  Lumion''s developer surface includes support and 13 more developer resources.'
plans:
- name: Lumion Plans Pricing
  plan_count: 3
  slug: lumion-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.18
      facet: regulatory
      mean: 15.1
      score: 29.6
      weight: 0.15
    base: 18.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.61
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Lumion Domain Security
  slug: lumion-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lumion Vulnerability Disclosure
  slug: lumion-vulnerability-disclosure
  summary_line: no policy recorded
slug: lumion
tags:
- Company
- 3D Rendering
- Architecture
- Visualization
- Software
website: https://lumion.com/
---
