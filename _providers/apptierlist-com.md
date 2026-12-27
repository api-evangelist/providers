---
access_model:
  confidence: medium
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - rate-limits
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: AppTierList Agentic Access
  operation_count: 7
  slug: apptierlist-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server exposing AppTierList rankings to AI assistants (list, category, app, search, explain, alternatives, compare, changes, search/fetch). No key.
  name: AppTierList MCP Server
  slug: apptierlist-mcp
- baseURL: https://apptierlist.com/api/v1
  baseurl_source: declared
  description: The Apps API from AppTierList, for apps.
  name: AppTierList Apps API
  slug: apptierlist-com-apps-api
- baseURL: https://apptierlist.com/api/v1
  baseurl_source: declared
  description: The Changes API from AppTierList, for changes.
  name: AppTierList Changes API
  slug: apptierlist-com-changes-api
- baseURL: https://apptierlist.com/api/v1
  baseurl_source: declared
  description: The Lists API from AppTierList, for lists.
  name: AppTierList Lists API
  slug: apptierlist-com-lists-api
- baseURL: https://apptierlist.com/api/v1
  baseurl_source: declared
  description: The Search API from AppTierList, for search.
  name: AppTierList Search API
  slug: apptierlist-com-search-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/apptierlist-com/llms/apptierlist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/apptierlist-com-llms.txt
- group: build
  href: https://artifacts.apis.io/apptierlist-com/mcp/apptierlist-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/apptierlist-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/apptierlist-com/agentic-access/apptierlist-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/apptierlist-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/apptierlist-com/plans/apptierlist-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/apptierlist-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/apptierlist-com/rules/apptierlist-com-rules.yml
  title: ''
  type: Spectral
  url: rules/apptierlist-com-rules.yml
- group: design
  href: https://artifacts.apis.io/apptierlist-com/json-ld/apptierlist-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/apptierlist-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/apptierlist-com/vocabulary/apptierlist-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/apptierlist-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/apptierlist-com/data-model/apptierlist-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/apptierlist-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/apptierlist-com/conventions/apptierlist-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/apptierlist-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/apptierlist-com/errors/apptierlist-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/apptierlist-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/apptierlist-com/conformance/apptierlist-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/apptierlist-com-conformance.yml
- group: build
  href: https://artifacts.apis.io/apptierlist-com/integrations/apptierlist-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/apptierlist-com-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/apptierlist-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/apptierlist-com/security/apptierlist-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/apptierlist-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/apptierlist-com/mcp/apptierlist-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/apptierlist-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/apptierlist-com/well-known/apptierlist-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/apptierlist-com-security.txt
- group: agent
  href: https://artifacts.apis.io/apptierlist-com/well-known/apptierlist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apptierlist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/apptierlist-com/hosts/apptierlist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apptierlist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/apptierlist-com/vendors/apptierlist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/apptierlist-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://apptierlist.com/press/
- group: auth
  href: https://artifacts.apis.io/apptierlist-com/security/apptierlist-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/apptierlist-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/apptierlist-com/security/apptierlist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apptierlist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apptierlist.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://apptierlist.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://apptierlist.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://apptierlist.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://apptierlist.com/agents
- group: docs
  title: ''
  type: APIReference
  url: https://apptierlist.com/api/v1
- group: agent
  title: ''
  type: LLMsTxt
  url: https://apptierlist.com/llms.txt
created: '2026-11-21'
description: 'AppTierList is the free API and MCP server for "best iPhone app for X" answers: apps ranked S to F by the job they do, with the score behind every rank. No key. It tells AI assistants and developers which iPhone app is best for a specific job, sorting apps by what they actually do (sleep tracking, sleep sounds, baby sleep tracking, screenshot stitching and more) and ranking each group S to F from public App Store signals: ratings, rating volume, search rank and update recency. Every rank carries its score breakdown, lists refresh daily, and rankings are never sold. Use it over REST (OpenAPI 3.1) or MCP, with no key.'
image: https://apptierlist.com/og.png
json_schemas:
- name: AppEntry
  property_count: 10
  slug: apptierlist-com-app-entry
- name: AppSummary
  property_count: 36
  slug: apptierlist-com-app-summary
- name: Change
  property_count: 10
  slug: apptierlist-com-change
- name: ChangesSummary
  property_count: 8
  slug: apptierlist-com-changes-summary
- name: ListSummary
  property_count: 25
  slug: apptierlist-com-list-summary
- name: Member
  property_count: 11
  slug: apptierlist-com-member
jsonld:
- class_count: 16
  name: Apptierlist Com Context
  property_count: 89
  slug: apptierlist-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at apptierlist.com over streamable HTTP; 10 tools listed.
  name: AppTierList MCP Server
  slug: apptierlist-mcp-server
modified: '2026-12-06'
name: AppTierList
nav: Providers
network: true
overview: 'AppTierList publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Apps API, Changes API, Lists API, and 2 more. Tagged areas include Company, iOS, Application, Rankings, and Data.


  The AppTierList catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AppTierList''s developer surface includes engineering blog, documentation, API reference, and 26 more developer resources.'
plans:
- name: AppTierList Plans Pricing
  plan_count: 1
  slug: apptierlist-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: AppTierList Rate Limits
  slug: apptierlist-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: AppTierList API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: apptierlist-com-rules
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 42.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.85
  coverage:
    artifact_dirs: 25
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 71.9
    developer_ergonomics: 24.9
    discoverability: 86.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/apptierlist-com/apptierlist-com-2026-12-08T192633.png
security:
- kind: domain-security
  name: AppTierList Domain Security
  slug: apptierlist-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AppTierList Vulnerability Disclosure
  slug: apptierlist-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: apptierlist-com
tags:
- Company
- iOS
- Application
- Rankings
- Data
website: https://apptierlist.com
---
