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
- description: API documentation not publicly available; no machine‑readable contract discovered.
  name: Flytel API
  slug: flytel-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/flytel-fr/security/flytel-fr-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/flytel-fr-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/flytel-fr/llms/flytel-fr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flytel-fr-llms.txt
- group: agent
  href: https://artifacts.apis.io/flytel-fr/mcp/flytel-fr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flytel-fr-mcp.yml
- group: auth
  href: https://artifacts.apis.io/flytel-fr/well-known/flytel-fr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flytel-fr-security.txt
- group: agent
  href: https://artifacts.apis.io/flytel-fr/well-known/flytel-fr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flytel-fr-well-known.yml
- group: other
  href: https://artifacts.apis.io/flytel-fr/hosts/flytel-fr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flytel-fr-hosts.yml
- group: other
  href: https://artifacts.apis.io/flytel-fr/vendors/flytel-fr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flytel-fr-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://flytel.fr/guides
- group: auth
  href: https://artifacts.apis.io/flytel-fr/security/flytel-fr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flytel-fr-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flytel-fr/security/flytel-fr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flytel-fr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flytel.fr/
coverage:
  checked: '2026-11-08'
  detail: Guides page provides HTML documentation but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://flytel.fr/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: Flytel provides mobile phone plans tailored for Swiss cross‑border commuters, offering unlimited calls and SMS to and from Switzerland, data bundles ranging from 20 GB to 50 GB, and services on the Orange network. Plans start at €14.99 per month with no contract, featuring competitive pricing, flexible options, and a focus on seamless connectivity for residents of France bordering Switzerland.
image: https://flytel.fr/partage.png
layout: provider
mcp_servers:
- description: Remote MCP server at flytel.fr.
  name: Flytel MCP Server
  slug: flytel-fr-mcp-yml
modified: '2026-11-08'
name: Flytel
nav: Providers
network: true
overview: 'Flytel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, Mobile, Switzerland, France, and Cross-Border.


  Flytel''s developer surface includes documentation and 10 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.06
      facet: regulatory
      mean: 20.4
      score: 13.3
      weight: 0.15
    base: 10.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 76.7
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
    - france-iberia
  previous_composite: 9.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flytel-fr/flytel-fr-2026-12-08T210241.png
security:
- kind: domain-security
  name: Flytel Domain Security
  slug: flytel-fr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Flytel Vulnerability Disclosure
  slug: flytel-fr-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: flytel-fr
tags:
- Telecommunications
- Mobile
- Switzerland
- France
- Cross-Border
website: https://flytel.fr/
---
