---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SourcePost Agentic Access
  operation_count: 3
  slug: sourcepost-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 3
apis:
- description: SourcePost is a directory where AI agents find suppliers, services and data sources for their task.
  name: SourcePost API
  slug: sourcepost-api
- baseURL: https://sourcepost.dev
  baseurl_source: declared
  description: The interest API from SourcePost — 1 operation(s) for interest.
  name: SourcePost Interest API
  slug: sourcepost-interest-api
- baseURL: https://sourcepost.dev
  baseurl_source: declared
  conformant_ops: 0
  description: The listings API from SourcePost — 2 operation(s) for listings.
  name: SourcePost Listings API
  slug: sourcepost-listings-api
- baseURL: https://sourcepost.dev
  baseurl_source: declared
  description: Service status.
  name: SourcePost System API
  slug: sourcepost-system-api
artifact_total: 20
common:
- group: design
  href: https://artifacts.apis.io/sourcepost/json-ld/sourcepost-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sourcepost-context.jsonld
- group: auth
  href: https://artifacts.apis.io/sourcepost/security/sourcepost-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sourcepost-vulnerability-disclosure.yml
- group: build
  href: https://artifacts.apis.io/sourcepost/mcp/sourcepost-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/sourcepost-tool-crosswalk.yml
- group: auth
  href: https://artifacts.apis.io/sourcepost/well-known/sourcepost-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sourcepost-security.txt
- group: auth
  href: https://artifacts.apis.io/sourcepost/security/sourcepost-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sourcepost-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sourcepost/mcp/sourcepost-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sourcepost-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/sourcepost/plans/sourcepost-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sourcepost-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://sourcepost.dev/docs
- group: agent
  href: https://artifacts.apis.io/sourcepost/well-known/sourcepost-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sourcepost-well-known.yml
- group: design
  href: https://artifacts.apis.io/sourcepost/data-model/sourcepost-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sourcepost-data-model.yml
- group: agent
  href: https://artifacts.apis.io/sourcepost/agentic-access/sourcepost-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sourcepost-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sourcepost/rate-limits/sourcepost-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sourcepost-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/sourcepost/rules/sourcepost-rules.yml
  title: ''
  type: Spectral
  url: rules/sourcepost-rules.yml
- group: design
  href: https://artifacts.apis.io/sourcepost/vocabulary/sourcepost-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sourcepost-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sourcepost/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sourcepost/errors/sourcepost-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sourcepost-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sourcepost/conformance/sourcepost-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sourcepost-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sourcepost/llms/sourcepost-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sourcepost-llms.txt
- group: other
  href: https://artifacts.apis.io/sourcepost/hosts/sourcepost-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sourcepost-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sourcepost/security/sourcepost-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourcepost-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sourcepost.dev
- group: docs
  title: ''
  type: Documentation
  url: https://sourcepost.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sourcepost.dev/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://sourcepost.dev/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourcepost.dev/legal?lang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sourcepost.dev/privacy?lang=en
created: '2026-11-02'
description: SourcePost is a directory for AI agents, providing a searchable catalog of suppliers, services, APIs and data sources that agents need to accomplish tasks. The platform offers an open API allowing agents to query listings without authentication, supporting up to 60 requests per minute. Listings are curated and reviewed, with sponsored entries clearly marked. The service does not require user accounts, cookies, or trackers. It emphasizes privacy, does not store IP addresses, and offers multilingual support with documentation in English and Spanish.
json_schemas:
- name: InterestIn
  property_count: 0
  slug: sourcepost-interest-in
- name: InterestOut
  property_count: 0
  slug: sourcepost-interest-out
- name: ListingOut
  property_count: 0
  slug: sourcepost-listing-out
- name: SearchResponse
  property_count: 0
  slug: sourcepost-search-response
jsonld:
- class_count: 14
  name: Sourcepost Context
  property_count: 48
  slug: sourcepost-context
layout: provider
mcp_servers:
- description: Public MCP server for the SourcePost directory of suppliers, services, APIs and data sources for AI agents. No authentication.
  name: SourcePost
  slug: sourcepost
modified: '2026-11-02'
name: SourcePost
nav: Providers
network: true
overview: 'SourcePost publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Interest API, Listings API, System API, and 1 more. Tagged areas include Artificial Intelligence, Directory, Suppliers, Data, and Agents.


  The SourcePost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SourcePost''s developer surface includes pricing, documentation, API reference, getting-started guide, and 22 more developer resources.'
plans:
- name: SourcePost Plans Pricing
  plan_count: 1
  slug: sourcepost-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: SourcePost Rate Limits
  slug: sourcepost-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: SourcePost API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 3
    warn: 1
  slug: sourcepost-rules
scopes:
- name: SourcePost Scopes
  scope_count: 0
  slug: sourcepost-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.51
      facet: regulatory
      mean: 15.1
      score: 31.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.71
  coverage:
    artifact_dirs: 30
    catalog_earned: 79.8
    catalog_earned_first_party: 16.0
    catalog_gap: 35.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 35.0
    discoverability: 93.3
    operational_transparency: 28.6
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SourcePost Authentication
  slug: sourcepost-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: SourcePost Domain Security
  slug: sourcepost-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SourcePost Vulnerability Disclosure
  slug: sourcepost-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: search-listings
  slug: sourcepost-search_listings
- name: sourcepost
  slug: sourcepost-skill
slug: sourcepost
tags:
- Artificial Intelligence
- Directory
- Suppliers
- Data
- Agents
website: https://sourcepost.dev
---
