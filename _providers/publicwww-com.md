---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: PublicWWW Agentic Access
  operation_count: 15
  slug: publicwww-com-agentic-access
  summary_line: 15 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.publicwww.com
  baseurl_source: declared
  description: Plan, quota and limits.
  name: PublicWWW Account API
  slug: publicwww-com-account-api
- baseURL: https://api.publicwww.com
  baseurl_source: declared
  description: 'Saved lists of websites: create from a search or a list, combine, extract data from page source, build signatures, rename, delete.'
  name: PublicWWW Clusters API
  slug: publicwww-com-clusters-api
- baseURL: https://api.publicwww.com
  baseurl_source: declared
  description: Websites whose page source contains the query.
  name: PublicWWW Search API
  slug: publicwww-com-search-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/publicwww-com/capabilities/publicwww-com-capability-edges.yml
  title: PublicWWW Business Capability Map
  type: CapabilityMap
  url: capabilities/publicwww-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/publicwww-com/agentic-access/publicwww-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/publicwww-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/publicwww-com/rate-limits/publicwww-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/publicwww-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/publicwww-com/plans/publicwww-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/publicwww-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/publicwww-com/rules/publicwww-com-rules.yml
  title: ''
  type: Spectral
  url: rules/publicwww-com-rules.yml
- group: design
  href: https://artifacts.apis.io/publicwww-com/json-ld/publicwww-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/publicwww-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/publicwww-com/vocabulary/publicwww-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/publicwww-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/publicwww-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/publicwww-com/data-model/publicwww-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/publicwww-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/publicwww-com/authentication/publicwww-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/publicwww-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/publicwww-com/errors/publicwww-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/publicwww-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/publicwww-com/conformance/publicwww-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/publicwww-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/publicwww-com/llms/publicwww-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/publicwww-com-llms.txt
- group: build
  href: https://artifacts.apis.io/publicwww-com/mcp/publicwww-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/publicwww-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/publicwww-com/mcp/publicwww-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/publicwww-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/publicwww-com/well-known/publicwww-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/publicwww-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/publicwww-com/hosts/publicwww-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/publicwww-com-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.publicwww.com`
- group: auth
  href: https://artifacts.apis.io/publicwww-com/security/publicwww-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/publicwww-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://publicwww.com/
- group: docs
  title: ''
  type: Documentation
  url: https://publicwww.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://publicwww.com/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://publicwww.com/prices.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://publicwww.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://publicwww.com/privacy.html
created: '2026-11-22'
description: 'publicwww-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
json_schemas:
- name: Account
  property_count: 7
  slug: publicwww-com-account
- name: Cluster
  property_count: 18
  slug: publicwww-com-cluster
- name: CreateClusterRequest
  property_count: 4
  slug: publicwww-com-create-cluster-request
- name: ExtractRequest
  property_count: 9
  slug: publicwww-com-extract-request
- name: ExtractResponse
  property_count: 15
  slug: publicwww-com-extract-response
- name: SignaturesResponse
  property_count: 22
  slug: publicwww-com-signatures-response
jsonld:
- class_count: 16
  name: Publicwww Com Context
  property_count: 67
  slug: publicwww-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.publicwww.com.
  name: PublicWWW MCP Server
  slug: publicwww-com-mcp-yml
modified: '2026-11-22'
name: PublicWWW
nav: Providers
network: true
overview: 'PublicWWW publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Clusters API, and Search API. Tagged areas include Source Code Search, Web Search Engine, Digital Marketing Research, Affiliate Marketing, and AI Assistant.


  The PublicWWW catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PublicWWW''s developer surface includes authentication, documentation, API reference, pricing, and 21 more developer resources.'
plans:
- name: PublicWWW Plans Pricing
  plan_count: 3
  slug: publicwww-com-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 2
  name: PublicWWW Rate Limits
  slug: publicwww-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: PublicWWW API Rules
  rule_count: 55
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 1
  slug: publicwww-com-rules
score:
  band: developing
  composite: 46.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 17.9
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.41
  coverage:
    artifact_dirs: 23
    catalog_earned: 75.8
    catalog_earned_first_party: 20.0
    catalog_gap: 39.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 72.6
    developer_ergonomics: 34.3
    discoverability: 63.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PublicWWW Authentication
  slug: publicwww-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PublicWWW Domain Security
  slug: publicwww-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 2
skills:
- name: publicwww-com-manage-cluster
  slug: publicwww-com-manage-cluster
  url: https://artifacts.apis.io/publicwww-com/skills/publicwww-com-manage-cluster.md
- name: publicwww-com-search-websites
  slug: publicwww-com-search-websites
  url: https://artifacts.apis.io/publicwww-com/skills/publicwww-com-search-websites.md
slug: publicwww-com
tags:
- Source Code Search
- Web Search Engine
- Digital Marketing Research
- Affiliate Marketing
- AI Assistant
website: https://publicwww.com/
---
