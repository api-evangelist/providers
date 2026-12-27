---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: bearer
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
    mcp_registry_listing: hosted
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) exposing Coupure-Elec.fr collaborative outage data as tools for AI agents (get_city_outage_status, list_recent_outages, get_global_stats, get_network_quality, repor
  name: Coupure-Elec MCP Server
  slug: coupure-elec-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/coupure-elec-fr/rate-limits/coupure-elec-fr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/coupure-elec-fr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/coupure-elec-fr/conventions/coupure-elec-fr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/coupure-elec-fr-conventions.yml
- group: auth
  href: https://artifacts.apis.io/coupure-elec-fr/authentication/coupure-elec-fr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coupure-elec-fr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coupure-elec-fr/scopes/coupure-elec-fr-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coupure-elec-fr-scopes.yml
- group: build
  href: https://artifacts.apis.io/coupure-elec-fr/mcp/coupure-elec-fr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/coupure-elec-fr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/coupure-elec-fr/mcp/coupure-elec-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coupure-elec-fr-mcp.yml
- group: other
  href: https://artifacts.apis.io/coupure-elec-fr/hosts/coupure-elec-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coupure-elec-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/coupure-elec-fr/vendors/coupure-elec-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coupure-elec-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coupure-elec-fr/security/coupure-elec-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coupure-elec-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.coupure-elec.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://www.coupure-elec.fr/mcp
- group: start
  title: ''
  type: SignUp
  url: https://www.coupure-elec.fr/mcp
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.coupure-elec.fr/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coupure-elec.fr/politique-confidentialite
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.coupure-elec.fr/mentions-legales
- group: other
  href: https://artifacts.apis.io/coupure-elec-fr/privacy/coupure-elec-fr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/coupure-elec-fr-privacy-policy.yml
created: '2026-11-04'
description: Coupure-Elec.fr is a French collaborative platform for reporting and tracking electricity outages (coupures électriques) across France in real time, with an interactive map, per-city and per-region outage pages, statistics and official Enedis network-quality figures. It is published by Neuf et demi SARL (Nantes, France) and exposes its outage data to AI agents through a remote MCP server (Streamable HTTP at https://www.coupure-elec.fr/api/mcp) authenticated with a partner bearer key issued on request, offering tools to query city outage status, recent outages, global stats and network quality, and optionally to report an outage.
image: https://www.coupure-elec.fr/favicon.ico
layout: provider
mcp_servers:
- description: Official remote MCP server published by Coupure-Elec.fr (Neuf et demi SARL). It exposes the site's collaborative French electricity-outage data as tools for AI agents. Access requires a partner key, i
  name: Coupure-Elec MCP Server
  slug: coupure-elec-mcp-server
modified: '2026-11-04'
name: Coupure-Elec.fr
nav: Providers
network: true
overview: 'Coupure-Elec.fr is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Electricity, Power Outages, Energy, and France.


  Coupure-Elec.fr''s developer surface includes authentication, documentation, signup flow, and 13 more developer resources.'
plans:
- name: Coupure-Elec.fr Plans Pricing
  plan_count: 0
  slug: coupure-elec-fr-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Coupure-Elec.fr Rate Limits
  slug: coupure-elec-fr-rate-limits
scopes:
- name: Coupure-Elec.fr Scopes
  scope_count: 2
  slug: coupure-elec-fr-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.65
      facet: regulatory
      mean: 13.2
      score: 17.5
      weight: 0.15
    base: 19.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.75
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 68.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 19.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 17.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Coupure-Elec.fr Authentication
  slug: coupure-elec-fr-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Coupure-Elec.fr Domain Security
  slug: coupure-elec-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: coupure-elec-fr
tags:
- Company
- Electricity
- Power Outages
- Energy
- France
- MCP
- Crowdsourcing
- Open Data
website: https://www.coupure-elec.fr/
---
