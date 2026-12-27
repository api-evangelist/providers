---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 2
  name: Searchcode Agentic Access
  operation_count: 7
  slug: searchcode-com-agentic-access
  summary_line: 7 operations · 6 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.searchcode.com
  baseurl_source: declared
  description: The Code Analyze API from Searchcode — 1 operation(s) for code analyze.
  name: Searchcode Code Analyze API
  slug: searchcode-com-code-analyze-api
- baseURL: https://api.searchcode.com
  baseurl_source: declared
  description: The Code File Tree API from Searchcode — 1 operation(s) for code file tree.
  name: Searchcode Code File Tree API
  slug: searchcode-com-code-file-tree-api
- baseURL: https://api.searchcode.com
  baseurl_source: declared
  description: The Code Find Usages API from Searchcode — 1 operation(s) for code find usages.
  name: Searchcode Code Find Usages API
  slug: searchcode-com-code-find-usages-api
- baseURL: https://api.searchcode.com
  baseurl_source: declared
  description: The Code Get File API from Searchcode — 1 operation(s) for code get file.
  name: Searchcode Code Get File API
  slug: searchcode-com-code-get-file-api
- baseURL: https://api.searchcode.com
  baseurl_source: declared
  description: The Code Get Files API from Searchcode — 1 operation(s) for code get files.
  name: Searchcode Code Get Files API
  slug: searchcode-com-code-get-files-api
- baseURL: https://api.searchcode.com
  baseurl_source: declared
  description: The Code Get Findings API from Searchcode — 1 operation(s) for code get findings.
  name: Searchcode Code Get Findings API
  slug: searchcode-com-code-get-findings-api
- baseURL: https://api.searchcode.com
  baseurl_source: declared
  description: The Code Search API from Searchcode — 1 operation(s) for code search.
  name: Searchcode Code Search API
  slug: searchcode-com-code-search-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/searchcode-com/agentic-access/searchcode-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/searchcode-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/searchcode-com/rules/searchcode-com-rules.yml
  title: ''
  type: Spectral
  url: rules/searchcode-com-rules.yml
- group: design
  href: https://artifacts.apis.io/searchcode-com/json-ld/searchcode-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/searchcode-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/searchcode-com/vocabulary/searchcode-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/searchcode-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/searchcode-com/data-model/searchcode-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/searchcode-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/searchcode-com/authentication/searchcode-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/searchcode-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/searchcode-com/errors/searchcode-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/searchcode-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/searchcode-com/conformance/searchcode-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/searchcode-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/searchcode-com/llms/searchcode-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/searchcode-com-llms.txt
- group: build
  href: https://artifacts.apis.io/searchcode-com/mcp/searchcode-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/searchcode-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/searchcode-com/mcp/searchcode-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/searchcode-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/searchcode-com/well-known/searchcode-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/searchcode-com-security.txt
- group: agent
  href: https://artifacts.apis.io/searchcode-com/well-known/searchcode-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/searchcode-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/searchcode-com/hosts/searchcode-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/searchcode-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://searchcode.com/security/
- group: operate
  title: ''
  type: ChangeLog
  url: https://searchcode.com/enterprise/docs/changelog/
- group: auth
  href: https://artifacts.apis.io/searchcode-com/security/searchcode-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/searchcode-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/searchcode-com/security/searchcode-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/searchcode-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://searchcode.com/
- group: docs
  title: ''
  type: Documentation
  url: https://searchcode.com/enterprise/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://searchcode.com/openapi.json
created: '2026-11-23'
description: Searchcode provides a MCP server delivering structured code intelligence for large language models. It enables analysis, search, and retrieval of code from any public git repository, achieving up to 99% token reduction. The platform offers powerful code search capabilities, documentation, and enterprise features for developers and AI applications.
image: https://searchcode.com/og-image.png
jsonld:
- class_count: 1
  name: Searchcode Com Context
  property_count: 1
  slug: searchcode-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.searchcode.com.
  name: Searchcode MCP Server
  slug: searchcode-com-mcp-yml
modified: '2026-11-23'
name: Searchcode
nav: Providers
network: true
overview: 'Searchcode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Code Analyze API, Code File Tree API, Code Find Usages API, and 4 more. Tagged areas include Code Intelligence, Search, LLM, and Developer Tools.


  The Searchcode catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Searchcode''s developer surface includes authentication, changelog, documentation, API reference, and 17 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Searchcode API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: searchcode-com-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.58
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 50.4
    developer_ergonomics: 27.9
    discoverability: 76.7
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Searchcode Authentication
  slug: searchcode-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Searchcode Domain Security
  slug: searchcode-com-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Searchcode Vulnerability Disclosure
  slug: searchcode-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: searchcode-com
tags:
- Code Intelligence
- Search
- LLM
- Developer Tools
website: https://searchcode.com/
---
