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
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TrustedByPeople Agentic Access
  operation_count: 3
  slug: trustedbypeople-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://trustedbypeople.com
  baseurl_source: declared
  description: The Check API from TrustedByPeople, for check.
  name: TrustedByPeople Check API
  slug: trustedbypeople-check-api
- baseURL: https://trustedbypeople.com
  baseurl_source: declared
  description: The Reviews API from TrustedByPeople, for reviews.
  name: TrustedByPeople Reviews API
  slug: trustedbypeople-reviews-api
- baseURL: https://trustedbypeople.com
  baseurl_source: declared
  description: The Search API from TrustedByPeople, for search.
  name: TrustedByPeople Search API
  slug: trustedbypeople-search-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/trustedbypeople/agentic-access/trustedbypeople-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustedbypeople-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/trustedbypeople/rules/trustedbypeople-rules.yml
  title: ''
  type: Spectral
  url: rules/trustedbypeople-rules.yml
- group: design
  href: https://artifacts.apis.io/trustedbypeople/errors/trustedbypeople-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustedbypeople-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustedbypeople/conformance/trustedbypeople-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustedbypeople-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustedbypeople/llms/trustedbypeople-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustedbypeople-llms.txt
- group: build
  href: https://artifacts.apis.io/trustedbypeople/mcp/trustedbypeople-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/trustedbypeople-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/trustedbypeople/mcp/trustedbypeople-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trustedbypeople-mcp.yml
- group: other
  href: https://artifacts.apis.io/trustedbypeople/hosts/trustedbypeople-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustedbypeople-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://trustedbypeople.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/trustedbypeople/security/trustedbypeople-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustedbypeople-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustedbypeople.com/
- group: docs
  title: ''
  type: Documentation
  url: https://trustedbypeople.com/api/openapi.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustedbypeople.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustedbypeople.com/terms
created: '2026-12-05'
description: TrustedByPeople is a platform that aggregates honest reviews of companies and websites, allowing users to see who is trusted before making purchasing decisions. The service offers free JSON APIs for checking trust scores, searching reviews, and accessing detailed review data. It also provides an OpenAPI specification and MCP tools for developers to integrate trust checks into their applications. The site includes multilingual support and a commitment to transparency about its operations and funding.
image: https://trustedbypeople.com/static/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at trustedbypeople.com.
  name: TrustedByPeople MCP Server
  slug: trustedbypeople-mcp-yml
modified: '2026-12-05'
name: TrustedByPeople
nav: Providers
network: true
overview: 'TrustedByPeople publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Check API, Reviews API, and Search API. Tagged areas include Company, Reviews, Trust, and JSON.


  The TrustedByPeople catalog on APIs.io includes 1 Spectral governance ruleset.


  TrustedByPeople''s developer surface includes API reference, documentation, and 12 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: TrustedByPeople API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: trustedbypeople-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 30.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.02
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 63.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 47.6
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: TrustedByPeople Domain Security
  slug: trustedbypeople-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trustedbypeople
tags:
- Company
- Reviews
- Trust
- JSON
website: https://trustedbypeople.com/
---
