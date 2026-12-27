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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Product documentation and support resources for Entogo's clean‑energy equipment.
  name: Entogo API
  slug: entogo-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://entogo.ca/privacy
- group: agent
  href: https://artifacts.apis.io/entogo-ca/llms/entogo-ca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entogo-ca-llms.txt
- group: agent
  href: https://artifacts.apis.io/entogo-ca/mcp/entogo-ca-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/entogo-ca-mcp.yml
- group: auth
  href: https://artifacts.apis.io/entogo-ca/well-known/entogo-ca-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entogo-ca-security.txt
- group: agent
  href: https://artifacts.apis.io/entogo-ca/well-known/entogo-ca-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entogo-ca-well-known.yml
- group: other
  href: https://artifacts.apis.io/entogo-ca/hosts/entogo-ca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entogo-ca-hosts.yml
- group: other
  href: https://artifacts.apis.io/entogo-ca/vendors/entogo-ca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entogo-ca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entogo.ca/terms/
- group: operate
  title: ''
  type: Support
  url: https://entogo.ca/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entogo.ca/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://entogo.ca/support/documentation/
- group: auth
  href: https://artifacts.apis.io/entogo-ca/security/entogo-ca-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entogo-ca-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entogo-ca/security/entogo-ca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entogo-ca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entogo.ca/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://entogo.ca/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-07'
  detail: Documentation is provided as markdown pages without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://entogo.ca/support/documentation/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Entogo is a Canadian clean‑energy and electrical‑power equipment company headquartered in Toronto, with a manufacturing facility in China. It provides transformers, substations, switchgear, battery energy storage systems, EV charging solutions, and integrated photovoltaic‑storage‑charging systems for North America and global markets. The company focuses on sustainable power infrastructure and offers engineering support, long‑term service, and certification compliance.
image: https://entogo.ca/og-cover.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at entogo.ca.
  name: Entogo MCP Server
  slug: entogo-ca-mcp-yml
modified: '2026-11-06'
name: Entogo
nav: Providers
network: true
overview: 'Entogo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Cleantech, Transformers, and Switchgear.


  Entogo''s developer surface includes support, documentation, and 13 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 16.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.13
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Entogo Domain Security
  slug: entogo-ca-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Entogo Vulnerability Disclosure
  slug: entogo-ca-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: entogo-ca
tags:
- Company
- Energy
- Cleantech
- Transformers
- Switchgear
website: https://entogo.ca/
---
