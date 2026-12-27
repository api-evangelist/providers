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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GenTender Agentic Access
  operation_count: 7
  slug: gentender-ru-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://gentender.ru
  baseurl_source: declared
  description: The Agent API from GenTender — 1 operation(s) for agent.
  name: GenTender Agent API
  slug: gentender-ru-agent-api
- baseURL: https://gentender.ru
  baseurl_source: declared
  description: The Gisp API from GenTender — 2 operation(s) for gisp.
  name: GenTender Gisp API
  slug: gentender-ru-gisp-api
- baseURL: https://gentender.ru
  baseurl_source: declared
  description: The Predictor API from GenTender — 1 operation(s) for predictor.
  name: GenTender Predictor API
  slug: gentender-ru-predictor-api
- baseURL: https://gentender.ru
  baseurl_source: declared
  description: The Tenders API from GenTender — 3 operation(s) for tenders.
  name: GenTender Tenders API
  slug: gentender-ru-tenders-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/gentender-ru/capabilities/gentender-ru-capability-edges.yml
  title: GenTender Business Capability Map
  type: CapabilityMap
  url: capabilities/gentender-ru-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gentender-ru/agentic-access/gentender-ru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gentender-ru-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gentender-ru/rules/gentender-ru-rules.yml
  title: ''
  type: Spectral
  url: rules/gentender-ru-rules.yml
- group: design
  href: https://artifacts.apis.io/gentender-ru/errors/gentender-ru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gentender-ru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gentender-ru/conformance/gentender-ru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gentender-ru-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gentender-ru/llms/gentender-ru-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gentender-ru-llms.txt
- group: agent
  href: https://artifacts.apis.io/gentender-ru/mcp/gentender-ru-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gentender-ru-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gentender-ru/well-known/gentender-ru-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gentender-ru-well-known.yml
- group: other
  href: https://artifacts.apis.io/gentender-ru/hosts/gentender-ru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gentender-ru-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gentender.ru/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gentender.ru/privacy
- group: auth
  href: https://artifacts.apis.io/gentender-ru/security/gentender-ru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gentender-ru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gentender.ru/
created: '2026-11-09'
description: GenTender is a Russian SaaS platform that automates the creation of tender applications for public procurement under Russian legislation (44‑FZ, 223‑FZ). Using AI, it reads technical specifications, prepares cost estimates, financial statements, and full tender packages, offering rapid 5‑minute submission. The service includes import from the Russian Unified Information System (EIS), manufacturer search, and compliance checks, targeting businesses seeking efficient government contract bidding.
image: https://gentender.ru/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at gentender.ru.
  name: GenTender MCP Server
  slug: gentender-ru-mcp-yml
modified: '2026-11-09'
name: GenTender
nav: Providers
network: true
overview: 'GenTender publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Agent API, Gisp API, Predictor API, and 1 more. Tagged areas include Software-as-a-Service, Procurement, Artificial Intelligence, Russian, and Government.


  The GenTender catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: GenTender API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: gentender-ru-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.76
      facet: regulatory
      mean: 13.3
      score: 18.4
      weight: 0.15
    base: 29.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.41
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 52.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: GenTender Domain Security
  slug: gentender-ru-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gentender-ru
tags:
- Software-as-a-Service
- Procurement
- Artificial Intelligence
- Russian
- Government
website: https://gentender.ru/
---
