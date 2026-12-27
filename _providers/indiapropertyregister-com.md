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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: false
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API providing access to Indian land and property records.
  name: India Property Register API
  slug: india-property-register-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://indiapropertyregister.com/terms
- group: design
  href: https://artifacts.apis.io/indiapropertyregister-com/conformance/indiapropertyregister-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/indiapropertyregister-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/indiapropertyregister-com/llms/indiapropertyregister-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/indiapropertyregister-com-llms.txt
- group: other
  href: https://artifacts.apis.io/indiapropertyregister-com/a2a/indiapropertyregister-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/indiapropertyregister-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/indiapropertyregister-com/well-known/indiapropertyregister-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/indiapropertyregister-com-security.txt
- group: agent
  href: https://artifacts.apis.io/indiapropertyregister-com/well-known/indiapropertyregister-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/indiapropertyregister-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/indiapropertyregister-com/hosts/indiapropertyregister-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/indiapropertyregister-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/indiapropertyregister-com/vendors/indiapropertyregister-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/indiapropertyregister-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/indiapropertyregister-com/security/indiapropertyregister-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/indiapropertyregister-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/indiapropertyregister-com/security/indiapropertyregister-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/indiapropertyregister-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://indiapropertyregister.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://indiapropertyregister.com/.well-known/agent-skills/index.json
created: '2026-11-12'
description: India Property Register provides a comprehensive API and MCP server for accessing India's land and property records. It aggregates public government data across all states, districts, tehsils, and villages, offering details on plots, owners, deeds, auctions, RERA projects, forest and land‑acquisition notices, and more. The service enables developers to integrate property search, tax information, and legal records into applications, with free read‑only access and prepaid usage for higher volumes.
layout: provider
modified: '2026-11-12'
name: India Property Register
nav: Providers
network: true
overview: India Property Register is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Property, Land, Government Data, India, and Real Estate.
random_paper: 11
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.36
      facet: regulatory
      mean: 13.3
      score: 22.4
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 80.4
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 12.4
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: India Property Register Domain Security
  slug: indiapropertyregister-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: India Property Register Vulnerability Disclosure
  slug: indiapropertyregister-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: indiapropertyregister-com
tags:
- Property
- Land
- Government Data
- India
- Real Estate
website: https://indiapropertyregister.com/
---
