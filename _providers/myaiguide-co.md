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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for My AI Guide providing access to AI tool listings and data. Documentation is at https://myaiguide.co/guides/canva.
  name: My AI Guide API
  slug: my-ai-guide-api
- description: 'My AI Guide API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-18); not the provider''s own document.'
  name: My AI Guide API
  slug: myaiguide-co-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/myaiguide-co/rules/myaiguide-co-rules.yml
  title: ''
  type: Spectral
  url: rules/myaiguide-co-rules.yml
- group: design
  href: https://artifacts.apis.io/myaiguide-co/json-ld/myaiguide-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myaiguide-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/myaiguide-co/vocabulary/myaiguide-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myaiguide-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/myaiguide-co/data-model/myaiguide-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myaiguide-co-data-model.yml
- group: design
  href: https://artifacts.apis.io/myaiguide-co/errors/myaiguide-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myaiguide-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myaiguide-co/conformance/myaiguide-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myaiguide-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myaiguide-co/llms/myaiguide-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myaiguide-co-llms.txt
- group: build
  href: https://artifacts.apis.io/myaiguide-co/mcp/myaiguide-co-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/myaiguide-co-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/myaiguide-co/mcp/myaiguide-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/myaiguide-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/myaiguide-co/hosts/myaiguide-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myaiguide-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/myaiguide-co/vendors/myaiguide-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myaiguide-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myaiguide.co/terms
- group: start
  title: ''
  type: Sandbox
  url: https://myaiguide.co/repos/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myaiguide.co/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://myaiguide.co/news
- group: docs
  title: ''
  type: Documentation
  url: https://myaiguide.co/guides/canva
- group: company
  title: ''
  type: Blog
  url: https://myaiguide.co/blog
- group: auth
  href: https://artifacts.apis.io/myaiguide-co/security/myaiguide-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myaiguide-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myaiguide.co/
coverage:
  checked: '2026-11-20'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL files were found on the API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.myaiguide.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: My AI Guide is an independent AI tools directory published in the UK by A Hive Mind Ltd. It offers editorially curated listings of over 180 AI tools, verified pricing, transparent affiliate disclosures, and provides machine‑readable briefings for AI agents via llms.txt and a public MCP server. The site includes a blog, research articles, and resources for developers and businesses seeking AI solutions. Updated daily, it aims to help users discover, compare, and choose the best AI tools for their workflows.
image: https://myaiguide.co/api/og?title=Discover%20the%20Best%20AI%20Tools&description=Find,%20compare,%20and%20choose%20AI%20tools%20for%20your%20workflow
json_schemas:
- name: PostApiMcpRequest
  property_count: 3
  slug: myaiguide-co-post-api-mcp-request
jsonld:
- class_count: 1
  name: Myaiguide Co Context
  property_count: 3
  slug: myaiguide-co-context
layout: provider
mcp_servers:
- description: Remote MCP server at myaiguide.co.
  name: My AI Guide MCP Server
  slug: myaiguide-co-mcp-yml
modified: '2026-11-18'
name: My AI Guide
nav: Providers
network: true
overview: 'My AI Guide is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Tools, Directory, United Kingdom, and Affiliates.


  The My AI Guide catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  My AI Guide''s developer surface includes sandbox, documentation, engineering blog, and 16 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: My AI Guide API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: myaiguide-co-rules
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 48.2
    catalog_earned_first_party: 0.0
    catalog_gap: 66.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 17.5
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: My AI Guide Domain Security
  slug: myaiguide-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: myaiguide-co
tags:
- Artificial Intelligence
- Tools
- Directory
- United Kingdom
- Affiliates
website: https://myaiguide.co/
---
