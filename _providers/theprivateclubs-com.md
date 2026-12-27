---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Private Clubs Agentic Access
  operation_count: 5
  slug: theprivateclubs-com-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- baseURL: https://www.theprivateclubs.com
  baseurl_source: declared
  description: Search the club directory
  name: Private Clubs Clubs API
  slug: theprivateclubs-com-clubs-api
- baseURL: https://www.theprivateclubs.com
  baseurl_source: declared
  description: Files that describe the site to AI tools
  name: Private Clubs Discovery API
  slug: theprivateclubs-com-discovery-api
- baseURL: https://www.theprivateclubs.com
  baseurl_source: declared
  description: The Mcp API from Private Clubs — 1 operation(s) for mcp.
  name: Private Clubs MCP API
  slug: theprivateclubs-com-mcp-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/theprivateclubs-com/capabilities/theprivateclubs-com-capability-edges.yml
  title: Private Clubs Business Capability Map
  type: CapabilityMap
  url: capabilities/theprivateclubs-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/theprivateclubs-com/agentic-access/theprivateclubs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/theprivateclubs-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/theprivateclubs-com/rules/theprivateclubs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/theprivateclubs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/theprivateclubs-com/json-ld/theprivateclubs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/theprivateclubs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/theprivateclubs-com/vocabulary/theprivateclubs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/theprivateclubs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/theprivateclubs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/theprivateclubs-com/data-model/theprivateclubs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/theprivateclubs-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/theprivateclubs-com/conventions/theprivateclubs-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/theprivateclubs-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/theprivateclubs-com/security/theprivateclubs-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/theprivateclubs-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/theprivateclubs-com/errors/theprivateclubs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theprivateclubs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theprivateclubs-com/conformance/theprivateclubs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theprivateclubs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theprivateclubs-com/llms/theprivateclubs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theprivateclubs-com-llms.txt
- group: other
  href: https://artifacts.apis.io/theprivateclubs-com/a2a/theprivateclubs-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/theprivateclubs-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/theprivateclubs-com/mcp/theprivateclubs-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theprivateclubs-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/theprivateclubs-com/well-known/theprivateclubs-com-theprivateclubs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theprivateclubs-com-theprivateclubs-security.txt
- group: auth
  href: https://artifacts.apis.io/theprivateclubs-com/well-known/theprivateclubs-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theprivateclubs-com-security.txt
- group: agent
  href: https://artifacts.apis.io/theprivateclubs-com/well-known/theprivateclubs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theprivateclubs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theprivateclubs-com/hosts/theprivateclubs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theprivateclubs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theprivateclubs-com/vendors/theprivateclubs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theprivateclubs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theprivateclubs.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theprivateclubs.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.theprivateclubs.com/press
- group: commercial
  title: ''
  type: Pricing
  url: https://www.theprivateclubs.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.theprivateclubs.com/api/index
- group: docs
  title: ''
  type: Documentation
  url: https://docs.theprivateclubs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.theprivateclubs.com/reference/club-object
- group: auth
  href: https://artifacts.apis.io/theprivateclubs-com/security/theprivateclubs-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theprivateclubs-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theprivateclubs-com/security/theprivateclubs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theprivateclubs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theprivateclubs.com/
created: '2026-11-26'
description: Private Clubs is a global directory and discovery platform for exclusive private clubs, providing searchable listings, membership fee ranges, waitlist status, and detailed club profiles across continents. It aggregates data on club types, locations, initiation fees, annual dues, and offers tools for prospective members to compare and apply, aiming to bring transparency to a traditionally opaque industry.
image: https://www.theprivateclubs.com/og-home.jpg
json_schemas:
- name: ClubList
  property_count: 3
  slug: theprivateclubs-com-club-list
jsonld:
- class_count: 4
  name: Theprivateclubs Com Context
  property_count: 38
  slug: theprivateclubs-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.theprivateclubs.com.
  name: Private Clubs MCP Server
  slug: theprivateclubs-com-mcp-yml
modified: '2026-11-26'
name: Private Clubs
nav: Providers
network: true
overview: 'Private Clubs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Clubs API, Discovery API, and MCP API. Tagged areas include Private Clubs, Directory, Membership, Clubs, and Lifestyle.


  The Private Clubs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Private Clubs'' developer surface includes pricing, getting-started guide, documentation, API reference, and 25 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Private Clubs API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: theprivateclubs-com-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.61
  coverage:
    artifact_dirs: 22
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 64.5
    developer_ergonomics: 34.2
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Private Clubs Domain Security
  slug: theprivateclubs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Private Clubs Vulnerability Disclosure
  slug: theprivateclubs-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-clubs
  slug: theprivateclubs-com-getclubs
  url: https://artifacts.apis.io/theprivateclubs-com/skills/theprivateclubs-com-getclubs.md
slug: theprivateclubs-com
tags:
- Private Clubs
- Directory
- Membership
- Clubs
- Lifestyle
website: https://theprivateclubs.com/
---
