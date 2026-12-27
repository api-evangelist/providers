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
  type: Website
  url: https://www.ontruck.com
- group: other
  title: ''
  type: TransportSoftware
  url: https://www.ontruck.com/en/transport-software
- group: company
  title: ''
  type: About
  url: https://www.ontruck.com/en/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.ontruck.com/en/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.ontruck.com/en/shippers/register-company
- group: operate
  title: ''
  type: Support
  url: https://www.ontruck.com/en/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.ontruck.com/en/faq/general
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ontruck.com/en/shippers/terms-and-conditions-for-shippers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ontruck.com/en/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ontruck
- group: auth
  href: https://artifacts.apis.io/ontruck/security/ontruck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ontruck-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ontruck/terms/ontruck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ontruck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ontruck/privacy/ontruck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ontruck-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ontruck/eligibility/ontruck-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ontruck-eligibility.yml
created: '2026-07-17'
description: Ontruck is a Spanish road-freight technology platform that connects shippers (cargadores) with a network of professional carriers (transportistas) for full-truckload and less-than-truckload pallet, package, and parcel transport across Spain, France, and wider Europe. Shippers get instant AI-driven pricing, automated carrier assignment, real-time traceability, and digital documentation through service tiers (Economy, Flex, Express); carriers get access to freight loads with dynamic pricing and 24/7 support. Ontruck also packages its stack as "Ontruck AI Tech" — an AI pricing engine, AI routing engine, a predictive incident system, and a forecast/capacity planner — offered as transport-management software. The company operates a marketing and customer web surface plus an in-product shipper/carrier application; it publishes no public developer/API portal, OpenAPI, or SDKs at this time.
image: https://www.ontruck.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Ontruck
nav: Providers
network: true
overview: 'Ontruck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight, Road Transport, and Trucking.


  Ontruck''s developer surface includes engineering blog, signup flow, support, and 11 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 14.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.74
  coverage:
    artifact_dirs: 9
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
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 13.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ontruck/ontruck-2026-08-07T190427.png
security:
- kind: domain-security
  name: Ontruck Domain Security
  slug: ontruck-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ontruck
tags:
- Company
- Logistics
- Freight
- Road Transport
- Trucking
- Supply Chain
- Transport Management
- Artificial Intelligence
- Spain
- Europe
website: https://www.ontruck.com
---
