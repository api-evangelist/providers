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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FxLayer provides a FEMA compliance API for import/export processes, including IDPMS, EDPMS, bank letters, forms, and FX rates.
  name: FxLayer API
  slug: fxlayer-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/fxlayerhq-com/plans/fxlayerhq-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fxlayerhq-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fxlayerhq-com/conformance/fxlayerhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fxlayerhq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fxlayerhq-com/llms/fxlayerhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fxlayerhq-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fxlayerhq-com/mcp/fxlayerhq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fxlayerhq-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/fxlayerhq-com/hosts/fxlayerhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fxlayerhq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fxlayerhq-com/vendors/fxlayerhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fxlayerhq-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://fxlayerhq.com/security
- group: start
  title: ''
  type: Login
  url: https://fxlayerhq.com/login
- group: auth
  href: https://artifacts.apis.io/fxlayerhq-com/security/fxlayerhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fxlayerhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fxlayerhq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fxlayerhq.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://fxlayerhq.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://fxlayerhq.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fxlayerhq.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fxlayerhq.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://fxlayerhq.com/contact
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.fxlayerhq.com/openapi.json
  - status: 200
    url: https://fxlayerhq.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: FxLayer is a FEMA compliance platform built and run by Trianzor Private Limited, New Delhi. It helps Indian importers, exporters, and service firms manage export realisation, EDPMS, and IDPMS processes, ensuring regulatory compliance and streamlined cross‑border transactions.
image: https://fxlayerhq.com/static/assets/img/og-home.png
layout: provider
mcp_servers:
- description: Remote MCP server at fxlayerhq.com.
  name: FxLayer MCP Server
  slug: fxlayerhq-com-mcp-yml
modified: '2026-11-09'
name: FxLayer
nav: Providers
network: true
overview: 'FxLayer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Compliance, Trade, Export, and Import.


  FxLayer''s developer surface includes documentation, pricing, and 14 more developer resources.'
plans:
- name: FxLayer Plans Pricing
  plan_count: 4
  slug: fxlayerhq-com-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 26.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.02
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fxlayerhq-com/fxlayerhq-com-2026-12-08T211153.png
security:
- kind: domain-security
  name: FxLayer Domain Security
  slug: fxlayerhq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fxlayerhq-com
tags:
- Finance
- Compliance
- Trade
- Export
- Import
website: https://fxlayerhq.com/
---
