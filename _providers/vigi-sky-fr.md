---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 11.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/vigi-sky-fr/plans/vigi-sky-fr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vigi-sky-fr-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vigi-sky-fr/conformance/vigi-sky-fr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vigi-sky-fr-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vigi-sky-fr/llms/vigi-sky-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vigi-sky-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/vigi-sky-fr/mcp/vigi-sky-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vigi-sky-fr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vigi-sky-fr/well-known/vigi-sky-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vigi-sky-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/vigi-sky-fr/hosts/vigi-sky-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vigi-sky-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/vigi-sky-fr/vendors/vigi-sky-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vigi-sky-fr-vendors.yml
- group: auth
  href: https://artifacts.apis.io/vigi-sky-fr/security/vigi-sky-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vigi-sky-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vigi-sky.fr/
- group: docs
  title: ''
  type: Documentation
  url: https://vigi-sky.fr/mcp/documentation
- group: operate
  title: ''
  type: ChangeLog
  url: https://vigi-sky.fr/mcp/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vigi-sky.fr/confidentialite
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vigi-sky.fr/mentions-legales
coverage:
  checked: '2026-11-28'
  detail: The provider's MCP endpoint lists tools but no OpenAPI/GraphQL/AsyncAPI spec is available.
  evidence:
  - status: 405
    url: https://vigi-sky.fr/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Vigi‑Sky is a French citizen‑science observatory that lets anyone identify and track lights in the sky in real time. It provides tools for spotting meteors, satellites, the International Space Station, and other celestial events across France. Users can report observations, analyze videos, and access live radar maps, event calendars, and educational resources. The platform aggregates data from NOAA, MET Norway, and other sources to offer accurate, up‑to‑date sky information for enthusiasts and researchers alike.
image: https://vigi-sky.fr/og/vigi-sky.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at vigi-sky.fr.
  name: Vigi-Sky MCP Server
  slug: vigi-sky-fr-mcp-yml
modified: '2026-11-27'
name: Vigi-Sky
nav: Providers
network: true
overview: 'Vigi-Sky is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Astronomy, Citizen Science, France, Sky Observatory, and Open Data.


  Vigi-Sky''s developer surface includes documentation, changelog, and 11 more developer resources.'
plans:
- name: Vigi-Sky Plans Pricing
  plan_count: 3
  slug: vigi-sky-fr-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 13.3
      score: 13.1
      weight: 0.15
    base: 20.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vigi-Sky Domain Security
  slug: vigi-sky-fr-domain-security
  summary_line: TLSv1.3 · HSTS
slug: vigi-sky-fr
tags:
- Astronomy
- Citizen Science
- France
- Sky Observatory
- Open Data
website: https://vigi-sky.fr/
---
