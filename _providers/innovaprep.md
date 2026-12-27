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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Innovaprep e‑commerce platform
  name: Innovaprep API
  slug: innovaprep-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/innovaprep/llms/innovaprep-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innovaprep-llms.txt
- group: agent
  href: https://artifacts.apis.io/innovaprep/well-known/innovaprep-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/innovaprep-well-known.yml
- group: other
  href: https://artifacts.apis.io/innovaprep/hosts/innovaprep-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innovaprep-hosts.yml
- group: other
  href: https://artifacts.apis.io/innovaprep/vendors/innovaprep-vendors.yml
  title: ''
  type: Vendors
  url: vendors/innovaprep-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.innovaprep.com/pages/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://www.innovaprep.com/pages/contact-support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.innovaprep.com/pages/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.innovaprep.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://www.innovaprep.com/account/login
- group: auth
  href: https://artifacts.apis.io/innovaprep/security/innovaprep-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innovaprep-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.innovaprep.com
created: '2026-12-04'
description: InnovaPrep provides innovative sample recovery and workflow technologies for environmental monitoring, public health, and industrial applications. Their product portfolio includes FluidPrep, AirPrep, and specialized aerosol generators designed to enable efficient sample collection, concentration, and analysis across a range of sectors such as wastewater-based epidemiology, air quality monitoring, and biopharma research. The company focuses on delivering reliable, scalable solutions that support disease surveillance, outbreak monitoring, and quality assurance in food, beverage, and pharmaceutical industries.
image: http://www.innovaprep.com/cdn/shop/files/IP_Social_Sharing.png?v=1789489564
layout: provider
modified: '2026-12-04'
name: Innovaprep
nav: Providers
network: true
overview: 'Innovaprep is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sample Recovery, Environmental Monitoring, Biotechnology, and Industrial Solutions.


  Innovaprep''s developer surface includes support and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 13.3
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/innovaprep/innovaprep-2026-12-08T220646.png
security:
- kind: domain-security
  name: Innovaprep Domain Security
  slug: innovaprep-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: innovaprep
tags:
- Company
- Sample Recovery
- Environmental Monitoring
- Biotechnology
- Industrial Solutions
website: https://www.innovaprep.com
---
