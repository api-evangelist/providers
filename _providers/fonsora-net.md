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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Fonsora Agentic Access
  operation_count: 2
  slug: fonsora-net-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://fonsora.net
  baseurl_source: declared
  description: Keyless, read-only HTTP catalog at /data/catalog.json for searching published dataset editions and reading their records, manifests (terms, byte sizes, SHA-256 checksums), citations, schemas, rows, va
  name: Fonsora Data API
  slug: fonsora-net-data-api
- description: 'Remote, unauthenticated Model Context Protocol server exposing the dataset catalog to agents: search editions, read records, manifests, schemas, dictionaries, rows, values, analyses, bundles and geogr'
  name: Fonsora MCP Server
  slug: fonsora-net-mcp
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/fonsora-net/capabilities/fonsora-net-capability-edges.yml
  title: Fonsora Business Capability Map
  type: CapabilityMap
  url: capabilities/fonsora-net-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fonsora-net/agentic-access/fonsora-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fonsora-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fonsora-net/rules/fonsora-net-rules.yml
  title: ''
  type: Spectral
  url: rules/fonsora-net-rules.yml
- group: design
  href: https://artifacts.apis.io/fonsora-net/json-ld/fonsora-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fonsora-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/fonsora-net/vocabulary/fonsora-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fonsora-net-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fonsora-net/data-model/fonsora-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fonsora-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/fonsora-net/conventions/fonsora-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fonsora-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/fonsora-net/errors/fonsora-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fonsora-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fonsora-net/conformance/fonsora-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fonsora-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fonsora-net/mcp/fonsora-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fonsora-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fonsora-net/well-known/fonsora-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fonsora-net-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fonsora-net/llms/fonsora-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fonsora-net-llms.txt
- group: other
  href: https://artifacts.apis.io/fonsora-net/hosts/fonsora-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fonsora-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/fonsora-net/vendors/fonsora-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fonsora-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fonsora-net/security/fonsora-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fonsora-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fonsora.net
- group: docs
  title: ''
  type: APIReference
  url: https://fonsora.net/openapi.json
- group: other
  title: ''
  type: Sitemap
  url: https://fonsora.net/sitemap.xml
- group: docs
  title: ''
  type: Documentation
  url: https://fonsora.net/agents/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fonsora.net/api
created: '2026-11-30'
description: Fonsora offers a free, keyless dataset search API that lets AI agents, developers, and researchers discover and retrieve public datasets without needing an API key. The catalog provides machine‑readable JSON listings of dataset editions, including identifiers, names, URLs, row counts, and citation metadata in BibTeX, RIS, and CSL formats. Users can browse the catalog, obtain metadata, and download CSV or Parquet files directly, while clear licensing information and contact details are provided for each dataset. The service is openly documented with an OpenAPI description and a human‑friendly web interface.
jsonld:
- class_count: 3
  name: Fonsora Net Context
  property_count: 21
  slug: fonsora-net-context
layout: provider
mcp_servers:
- description: Remote MCP server at fonsora.net; 15 tools listed.
  name: Fonsora MCP server
  slug: fonsora-mcp-server
modified: '2026-12-06'
name: Fonsora
nav: Providers
network: true
overview: 'Fonsora publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Data API, and 1 more. Tagged areas include Company, Data, Catalog, Artificial Intelligence, and Datasets.


  The Fonsora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Fonsora''s developer surface includes API reference, documentation, and 18 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Fonsora API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: fonsora-net-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 31.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.93
  coverage:
    artifact_dirs: 23
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 51.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 25.6
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/fonsora-net/fonsora-net-2026-12-08T210342.png
security:
- kind: domain-security
  name: Fonsora Domain Security
  slug: fonsora-net-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fonsora-net
tags:
- Company
- Data
- Catalog
- Artificial Intelligence
- Datasets
website: https://fonsora.net
---
