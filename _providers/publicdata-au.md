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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: National Digital Agentic Access
  operation_count: 32
  slug: publicdata-au-agentic-access
  summary_line: 32 operations · 4 acting
api_count: 1
apis:
- baseURL: https://publicdata.au
  baseurl_source: declared
  description: The backlog API from National Digital — 5 operation(s) for backlog.
  name: National Digital Backlog API
  slug: publicdata-au-backlog-api
- baseURL: https://publicdata.au
  baseurl_source: declared
  description: The catalogue API from National Digital — 4 operation(s) for catalogue.
  name: National Digital Catalogue API
  slug: publicdata-au-catalogue-api
- baseURL: https://publicdata.au
  baseurl_source: declared
  description: The dataset API from National Digital — 7 operation(s) for dataset.
  name: National Digital Dataset API
  slug: publicdata-au-dataset-api
- baseURL: https://publicdata.au
  baseurl_source: declared
  description: The explorer API from National Digital — 2 operation(s) for explorer.
  name: National Digital Explorer API
  slug: publicdata-au-explorer-api
- baseURL: https://publicdata.au
  baseurl_source: declared
  description: The query API from National Digital — 5 operation(s) for query.
  name: National Digital Query API
  slug: publicdata-au-query-api
- baseURL: https://publicdata.au
  baseurl_source: declared
  description: The version API from National Digital — 7 operation(s) for version.
  name: National Digital Version API
  slug: publicdata-au-version-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/publicdata-au/capabilities/publicdata-au-capability-edges.yml
  title: National Digital Business Capability Map
  type: CapabilityMap
  url: capabilities/publicdata-au-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/publicdata-au/agentic-access/publicdata-au-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/publicdata-au-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/publicdata-au/rules/publicdata-au-rules.yml
  title: ''
  type: Spectral
  url: rules/publicdata-au-rules.yml
- group: design
  href: https://artifacts.apis.io/publicdata-au/json-ld/publicdata-au-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/publicdata-au-context.jsonld
- group: design
  href: https://artifacts.apis.io/publicdata-au/vocabulary/publicdata-au-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/publicdata-au-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/publicdata-au/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/publicdata-au/data-model/publicdata-au-data-model.yml
  title: ''
  type: DataModel
  url: data-model/publicdata-au-data-model.yml
- group: design
  href: https://artifacts.apis.io/publicdata-au/errors/publicdata-au-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/publicdata-au-problem-types.yml
- group: design
  href: https://artifacts.apis.io/publicdata-au/conformance/publicdata-au-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publicdata-au-conformance.yml
- group: agent
  href: https://artifacts.apis.io/publicdata-au/llms/publicdata-au-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publicdata-au-llms.txt
- group: agent
  href: https://artifacts.apis.io/publicdata-au/mcp/publicdata-au-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/publicdata-au-mcp.yml
- group: auth
  href: https://artifacts.apis.io/publicdata-au/well-known/publicdata-au-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/publicdata-au-security.txt
- group: agent
  href: https://artifacts.apis.io/publicdata-au/well-known/publicdata-au-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publicdata-au-well-known.yml
- group: other
  href: https://artifacts.apis.io/publicdata-au/hosts/publicdata-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publicdata-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/publicdata-au/vendors/publicdata-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/publicdata-au-vendors.yml
- group: build
  href: https://artifacts.apis.io/publicdata-au/packages/publicdata-au-packages.yml
  title: ''
  type: SDKs
  url: packages/publicdata-au-packages.yml
- group: build
  href: https://artifacts.apis.io/publicdata-au/packages/publicdata-au-packages.yml
  title: ''
  type: Packages
  url: packages/publicdata-au-packages.yml
- group: auth
  href: https://artifacts.apis.io/publicdata-au/security/publicdata-au-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/publicdata-au-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/publicdata-au/security/publicdata-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publicdata-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publicdata.au/
- group: docs
  title: ''
  type: Documentation
  url: https://publicdata.au/about/
- group: docs
  title: ''
  type: APIReference
  url: https://publicdata.au/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publicdata.au/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publicdata.au/privacy/
- group: auth
  title: ''
  type: Security
  url: https://publicdata.au/.well-known/security.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/National-Digital/publicdata.au
created: '2026-11-22'
description: National Digital operates publicdata.au, an independent republication platform for Australian government open data. The site aggregates datasets from multiple Australian governments, offering them in formats such as CSV, Excel, JSON, Parquet, and SQLite. It provides a searchable catalog, API access, and tools for publishers and agents to contribute and consume data. The service is run by a private software company based in Burleigh Heads, Queensland, and is not affiliated with any government agency.
image: https://publicdata.au/og/site.png?v=8917781d2473
jsonld:
- class_count: 1
  name: Publicdata Au Context
  property_count: 14
  slug: publicdata-au-context
layout: provider
mcp_servers:
- description: Remote MCP server at publicdata.au.
  name: National Digital MCP Server
  slug: publicdata-au-mcp-yml
modified: '2026-11-22'
name: National Digital
nav: Providers
network: true
overview: 'National Digital publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Backlog API, Catalogue API, Dataset API, and 3 more. Tagged areas include Company, Open Data, Australia, and Data.


  The National Digital catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  National Digital''s developer surface includes documentation, API reference, and 24 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: National Digital API Rules
  rule_count: 52
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 5
  slug: publicdata-au-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 13.3
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.57
  coverage:
    artifact_dirs: 21
    catalog_earned: 45.8
    catalog_earned_first_party: 0.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 54.0
    developer_ergonomics: 29.5
    discoverability: 76.7
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: National Digital Domain Security
  slug: publicdata-au-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: National Digital Vulnerability Disclosure
  slug: publicdata-au-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-catalog
  slug: publicdata-au-get-catalog
  url: https://artifacts.apis.io/publicdata-au/skills/publicdata-au-get-catalog.md
slug: publicdata-au
tags:
- Company
- Open Data
- Australia
- Data
website: https://publicdata.au/
---
