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
- description: API for accessing model catalog and metadata.
  name: Neural Net API
  slug: neural-net-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/theneuralnet-com/llms/theneuralnet-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theneuralnet-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/theneuralnet-com/mcp/theneuralnet-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theneuralnet-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/theneuralnet-com/hosts/theneuralnet-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theneuralnet-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theneuralnet-com/vendors/theneuralnet-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theneuralnet-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theneuralnet.com/models/openai/privacy-filter
- group: auth
  href: https://artifacts.apis.io/theneuralnet-com/security/theneuralnet-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theneuralnet-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theneuralnet.com/
- group: docs
  title: ''
  type: APIReference
  url: https://theneuralnet.com/api/models.json
- group: other
  title: ''
  type: Data
  url: https://theneuralnet.com/data/models.csv
- group: docs
  title: ''
  type: Documentation
  url: https://theneuralnet.com/about
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite documented API reference.
  evidence:
  - status: 200
    url: https://theneuralnet.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: The Neural Net is a publication platform that aggregates and curates AI model releases, research papers, and infrastructure updates. It provides a searchable catalog of model metadata, performance benchmarks, and deployment details, helping developers and researchers stay informed about the rapidly evolving AI landscape.
image: https://theneuralnet.com/opengraph-image?50bc39417ca9ea86
layout: provider
mcp_servers:
- description: Remote MCP server at theneuralnet.com.
  name: The Neural Net MCP Server
  slug: theneuralnet-com-mcp-yml
modified: '2026-11-26'
name: The Neural Net
nav: Providers
network: true
overview: 'The Neural Net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Publication, Catalog, Research, and Models.


  The Neural Net''s developer surface includes API reference, documentation, and 8 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 11.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.04
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Neural Net Domain Security
  slug: theneuralnet-com-domain-security
  summary_line: TLSv1.3
slug: theneuralnet-com
tags:
- Artificial Intelligence
- Publication
- Catalog
- Research
- Models
website: https://theneuralnet.com/
---
