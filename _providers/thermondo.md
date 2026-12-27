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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/thermondo/security/thermondo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thermondo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thermondo.de/
- group: auth
  href: https://artifacts.apis.io/thermondo/well-known/thermondo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thermondo-security.txt
- group: auth
  href: https://artifacts.apis.io/thermondo/security/thermondo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thermondo-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/thermondo/vulnerability-disclosure-policy
- group: agent
  href: https://artifacts.apis.io/thermondo/well-known/thermondo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thermondo-well-known.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thermondo
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/thermondo/tstack
created: '2026-07-17'
description: Thermondo is Germany's largest residential heating installer, focused on heat pumps, photovoltaic (solar) systems, home energy management (thermondo smart), dynamic electricity tariffs, financing and subsidy assistance, and maintenance and repair services for homeowners. Founded in 2013 and headquartered in Berlin, the company employs over 1,200 staff and has completed installations for more than 55,000 customers. Thermondo is a consumer-facing climate-energy provider and a portfolio company of HV Capital. It publishes no public developer API or documentation surface; it does operate a security.txt vulnerability-disclosure program and a GitHub organization. This profile was added to the API Evangelist network from HV Capital's portfolio and enriched with the public security surface that could be verified.
image: https://www.thermondo.de/favicon.ico
layout: provider
modified: '2026-07-21'
name: Thermondo
nav: Providers
network: true
overview: Thermondo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer; Climate Energy, Heat Pumps, Solar, and Home Energy.
random_paper: 16
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 13.2
      score: 12.2
      weight: 0.15
    base: 7.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 48.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/thermondo/thermondo-2026-09-02T163509.png
security:
- kind: domain-security
  name: Thermondo Domain Security
  slug: thermondo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Thermondo Vulnerability Disclosure
  slug: thermondo-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: thermondo
tags:
- Company
- Consumer; Climate Energy
- Heat Pumps
- Solar
- Home Energy
- Energy Management
- Climate Tech
website: https://www.thermondo.de/
---
