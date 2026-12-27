---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: false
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
api_count: 1
apis:
- description: Cibo Labs provides agricultural data APIs for pasture biomass, feed monitoring, land condition reports, and assessments.
  name: Cibo Labs API
  slug: cibo-labs-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/cibo-labs/plans/cibo-labs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cibo-labs-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/cibo-labs/well-known/cibo-labs-cibolabs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cibo-labs-cibolabs-security.txt
- group: agent
  href: https://artifacts.apis.io/cibo-labs/well-known/cibo-labs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cibo-labs-well-known.yml
- group: other
  href: https://artifacts.apis.io/cibo-labs/hosts/cibo-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cibo-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/cibo-labs/vendors/cibo-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cibo-labs-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.cibolabs.com.au/team
- group: start
  title: ''
  type: GettingStarted
  url: https://support.cibolabs.com.au/en/knowledge/cibo-labs-forage-budget-calculator-quick-start-guide
- group: auth
  href: https://artifacts.apis.io/cibo-labs/security/cibo-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cibo-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cibolabs.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.cibolabs.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://support.cibolabs.com.au/en/knowledge
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cibolabs.com.au/products
- group: start
  title: ''
  type: SignUp
  url: https://app.cibolabs.com.au/authentication/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cibolabs.atlassian.net/l/c/d8K4zAbN
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cibolabs.atlassian.net/l/c/d8K4zAbN
- group: company
  title: ''
  type: Blog
  url: https://blog.cibolabs.com.au/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cibolabs
- group: other
  title: ''
  type: Image
  url: https://www.cibolabs.com.au/hubfs/cibolabs.png
coverage:
  checked: '2026-10-28'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, AsyncAPI, or gRPC specifications were found.
  evidence:
  - status: 200
    url: https://www.cibolabs.com.au/products?hsLang=en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Cibo Labs Pty Ltd is an Australian agricultural data analytics company that provides satellite‑derived insights for farms, including pasture biomass, feed monitoring, land condition reports, and compliance assessments, empowering producers to make data‑driven decisions for profitability and sustainability.
layout: provider
modified: '2026-10-28'
name: Cibo Labs
nav: Providers
network: true
overview: 'Cibo Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Data Analytics, Geospatial, Satellite Imagery, and Farm Management.


  Cibo Labs'' developer surface includes getting-started guide, documentation, pricing, signup flow, engineering blog, and 13 more developer resources.'
plans:
- name: Cibo Labs Plans Pricing
  plan_count: 4
  slug: cibo-labs-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.7
      facet: regulatory
      mean: 15.1
      score: 10.4
      weight: 0.15
    base: 21.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.94
  coverage:
    artifact_dirs: 22
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.9
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cibo-labs/cibo-labs-2026-11-03T124142.png
security:
- kind: authentication
  name: Cibo Labs Authentication
  slug: cibo-labs-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Cibo Labs Domain Security
  slug: cibo-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cibo-labs
tags:
- Agriculture
- Data Analytics
- Geospatial
- Satellite Imagery
- Farm Management
website: https://www.cibolabs.com.au/
---
