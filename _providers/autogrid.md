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
    mcp_server: platform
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
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/autogrid/security/autogrid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autogrid-domain-security.yml
- group: design
  href: https://artifacts.apis.io/autogrid/conformance/autogrid-conformance.yml
  title: Protocol conformance profile (OpenADR 2.0a/2.0b VTN, IEEE 2030.5 CSIP server)
  type: Conformance
  url: conformance/autogrid-conformance.yml
- group: auth
  title: SunSpec Alliance certified products - AutoGrid (IEEE 2030.5 CSIP, certificate CS-000074)
  type: Compliance
  url: https://sunspec.org/contributing-members/autogrid-2/
- group: auth
  title: OpenADR Alliance certified product - OpenDR Server 2.0 (2.0b VTN)
  type: Certifications
  url: https://products.openadr.org/product/autogrid-systems-inc-opendr-server-2-0-2/
- group: auth
  title: OpenADR Alliance certified product - AutoGrid DROMS (2.0a VTN)
  type: Certifications
  url: https://products.openadr.org/product/autogrid-systems-inc-autogrid-droms/
- group: other
  href: https://artifacts.apis.io/autogrid/conformance/autogrid-ieee-2030-5-csip-pics.yml
  title: IEEE 2030.5 / CSIP PICS and Intertek lab test results (certificate CS-000074)
  type: Standards
  url: conformance/autogrid-ieee-2030-5-csip-pics.yml
- group: other
  href: https://artifacts.apis.io/autogrid/conformance/autogrid-openadr-pics.yml
  title: OpenADR 2.0a / 2.0b PICS and signed Declarations of Conformity
  type: Standards
  url: conformance/autogrid-openadr-pics.yml
- group: design
  href: https://artifacts.apis.io/autogrid/lifecycle/autogrid-lifecycle.yml
  title: Platform lifecycle - acquisition timeline and retirement of the AutoGrid surface
  type: Lifecycle
  url: lifecycle/autogrid-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/autogrid/packages/autogrid-packages.yml
  title: Client libraries - none published (registries searched)
  type: Packages
  url: packages/autogrid-packages.yml
- group: agent
  href: https://artifacts.apis.io/autogrid/llms/autogrid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autogrid-llms.txt
- group: company
  title: ''
  type: Website
  url: https://auto-grid.com/
- group: other
  title: ''
  type: ParentCompany
  url: https://uplight.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/auto-grid
- group: company
  title: ''
  type: About
  url: https://uplight.com/resources/derms/
- group: operate
  title: ''
  type: PressRelease
  url: https://uplight.com/press/uplight-to-acquire-autogrid/
created: '2026-07-27'
description: AutoGrid Systems is a United States grid-technology company founded in 2011 by Amit Narayan in Redwood City, California, that built AI and machine-learning software for distributed energy resource management (DERMS), virtual power plants, and automated demand response under the AutoGrid Flex platform, selling to investor-owned utilities, retailers, and aggregators rather than to end consumers. It sits on the grid-tech / DERMS layer of the energy value chain - a buyer and orchestrator of utility and device data, not a data custodian - so no Green Button, Consumer Data Right, or smart-meter data-sharing obligation attaches to it. Schneider Electric took control of AutoGrid and then sold it to Uplight in a deal announced 14 December 2023 and closed in early 2024; auto-grid.com now serves only a 270-byte meta-refresh to uplight.com (on an expired TLS certificate as of 27 July 2026) and every developer, docs, api, and data subdomain fails to resolve. Its API posture is therefore
  honestly none-published - no public developer portal, no OpenAPI, no SDK, no consumer usage API, and no open market data. Its machine-readable contract is instead expressed as protocol conformance, and that is real and still published by the certifying bodies. AutoGrid is a certified OpenADR 2.0a and 2.0b VTN (server) - AutoGrid DROMS and OpenDR Server 2.0, Simple HTTP + XMPP, pull and push - and holds SunSpec Alliance certificate CS-000074 for AutoGrid Flex as an IEEE 2030.5-2018 / CSIP server, tested by Intertek on 12 December 2023 and awarded 22 January 2024. Both surfaces authenticate with mutual TLS x.509 client certificates and were reachable only under commercial contract. The successor surface at docs.uplight.com is real but fully login-gated, redirecting anonymous visitors to a ReadMe dashboard login, and api.uplight.com answers HTTP 401 with "Invalid or no token provided" - partner and customer access only.
layout: provider
mcp_servers:
- description: Remote MCP server at uplight.com over HTTP.
  name: AutoGrid MCP Server
  slug: autogrid
- description: Remote MCP server at docs.uplight.com over HTTP.
  name: AutoGrid MCP Server
  slug: autogrid-2
modified: '2026-07-27'
name: AutoGrid
nav: Providers
network: true
overview: AutoGrid is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, United States, Utilities, Electricity, and Grid.
random_paper: 23
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.39
      facet: regulatory
      mean: 13.2
      score: 10.6
      weight: 0.15
    base: 9.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.2
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autogrid/autogrid-2026-08-07T161954.png
security:
- kind: domain-security
  name: AutoGrid Domain Security
  slug: autogrid-domain-security
  summary_line: DNSSEC · DMARC
slug: autogrid
tags:
- Energy
- United States
- Utilities
- Electricity
- Grid
- DERMS
- Distributed Energy Resources
- Virtual Power Plant
- Demand Response
- Acquired
- OpenADR
- IEEE 2030.5
- Smart Grid
- Conformance
website: https://auto-grid.com/
---
