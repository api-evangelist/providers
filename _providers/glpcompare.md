---
access_model:
  confidence: high
  gated: none
  gated_source: []
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - '{''url'': ''https://glpcompare.co/openapi.json'', ''status'': 200, ''note'': ''OpenAPI 3.1 declares no security and no securitySchemes; info.description: Free, read-only, no key''}'
  - '{''url'': ''https://glpcompare.co/api/mcp'', ''status'': 200, ''note'': ''tools/list answered without credentials''}'
  - '{''note'': ''Owner correction, hello@glpcompare.co 2026-12-02: REST endpoints and MCP server are public, read-only and free without an API key or account''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: GLPcompare Agentic Access
  operation_count: 3
  slug: glpcompare-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://glpcompare.co
  baseurl_source: declared
  description: Lists the GLP-1 medications GLPcompare tracks (GET /api/v1/medications), free and keyless.
  name: GLPcompare Medications API
  slug: glpcompare-medications-api
- baseURL: https://glpcompare.co
  baseurl_source: declared
  description: Finds current US cash prices for a GLP-1 medication ranked by cost per 30 days (GET /api/v1/prices), free and keyless.
  name: GLPcompare Prices API
  slug: glpcompare-prices-api
- baseURL: https://glpcompare.co
  baseurl_source: declared
  description: Returns the GLP-1 prices a named seller publishes (GET /api/v1/sellers), free and keyless.
  name: GLPcompare Sellers API
  slug: glpcompare-sellers-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/glpcompare/vocabulary/glpcompare-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glpcompare-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/glpcompare/integrations/glpcompare-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/glpcompare-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/glpcompare/agentic-access/glpcompare-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glpcompare-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/glpcompare/plans/glpcompare-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glpcompare-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/glpcompare/rules/glpcompare-rules.yml
  title: ''
  type: Spectral
  url: rules/glpcompare-rules.yml
- group: agent
  href: https://artifacts.apis.io/glpcompare/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/glpcompare/errors/glpcompare-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glpcompare-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glpcompare/conformance/glpcompare-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glpcompare-conformance.yml
- group: build
  href: https://artifacts.apis.io/glpcompare/mcp/glpcompare-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/glpcompare-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/glpcompare/well-known/glpcompare-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glpcompare-well-known.yml
- group: agent
  href: https://artifacts.apis.io/glpcompare/llms/glpcompare-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glpcompare-llms.txt
- group: other
  href: https://artifacts.apis.io/glpcompare/hosts/glpcompare-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glpcompare-hosts.yml
- group: other
  href: https://artifacts.apis.io/glpcompare/vendors/glpcompare-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glpcompare-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://glpcompare.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://glpcompare.co/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://glpcompare.co/news
- group: company
  title: ''
  type: Blog
  url: https://glpcompare.co/blog
- group: auth
  href: https://artifacts.apis.io/glpcompare/security/glpcompare-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glpcompare-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://glpcompare.co
- group: docs
  title: ''
  type: Documentation
  url: https://glpcompare.co/partners
- group: docs
  title: ''
  type: APIReference
  url: https://glpcompare.co/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://glpcompare.co/assistants
- group: other
  title: ''
  type: Methodology
  url: https://glpcompare.co/methodology
- group: agent
  href: https://artifacts.apis.io/glpcompare/mcp/glpcompare-mcp.yml
  title: GLPcompare MCP Server manifest
  type: MCPServer
  url: mcp/glpcompare-mcp.yml
created: '2026-11-08'
description: GLPcompare tracks current US self-pay (cash) prices for GLP-1 medications, compounded semaglutide and tirzepatide and brands such as Zepbound, Wegovy, Mounjaro and Ozempic, at telehealth sellers, pharmacies and manufacturer programs, each read on the seller's own page and dated. It publishes a free, read-only, keyless REST API (OpenAPI 3.1 at glpcompare.co/openapi.json) and a remote Model Context Protocol (MCP) server over Streamable HTTP at glpcompare.co/api/mcp, also free and keyless, with price, seller, medication and insurance-coverage lookup tools. The REST endpoints and the MCP server are two ways to get the same price data. Data is licensed CC BY 4.0.
image: https://glpcompare.co/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at glpcompare.co.
  name: GLPcompare MCP Server manifest
  slug: glpcompare-mcp-server-manifest
modified: '2026-12-06'
name: GLPcompare
nav: Providers
network: true
overview: 'GLPcompare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Medications API, Prices API, and Sellers API. Tagged areas include GLP-1, Pricing, Healthcare, Free, and MCP.


  The GLPcompare catalog on APIs.io includes 1 Spectral governance ruleset.


  GLPcompare''s developer surface includes engineering blog, documentation, API reference, getting-started guide, and 20 more developer resources.'
plans:
- name: GLPcompare Plans Pricing
  plan_count: 1
  slug: glpcompare-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: GLPcompare API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: glpcompare-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 38.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.39
  coverage:
    artifact_dirs: 22
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 59.3
    developer_ergonomics: 28.4
    discoverability: 86.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/glpcompare/glpcompare-2026-12-08T212548.png
security:
- kind: domain-security
  name: GLPcompare Domain Security
  slug: glpcompare-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glpcompare
tags:
- GLP-1
- Pricing
- Healthcare
- Free
- MCP
website: https://glpcompare.co
---
