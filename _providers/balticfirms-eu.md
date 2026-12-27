---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Baltic Firms Agentic Access
  operation_count: 38
  slug: balticfirms-eu-agentic-access
  summary_line: 38 operations · 2 acting
api_count: 1
apis:
- description: REST API providing company registration data for Lithuania, Latvia, and Estonia.
  name: Baltic Firms API
  slug: baltic-firms-api
- baseURL: https://www.balticfirms.eu
  baseurl_source: declared
  description: The Auth API from Baltic Firms, for auth.
  name: Baltic Firms Auth API
  slug: balticfirms-eu-auth-api
- baseURL: https://www.balticfirms.eu
  baseurl_source: declared
  description: The Companies API from Baltic Firms, for companies.
  name: Baltic Firms Companies API
  slug: balticfirms-eu-companies-api
- baseURL: https://www.balticfirms.eu
  baseurl_source: declared
  description: The Datasets API from Baltic Firms, for datasets.
  name: Baltic Firms Datasets API
  slug: balticfirms-eu-datasets-api
- baseURL: https://www.balticfirms.eu
  baseurl_source: declared
  description: The Feeds API from Baltic Firms, for feeds.
  name: Baltic Firms Feeds API
  slug: balticfirms-eu-feeds-api
- baseURL: https://www.balticfirms.eu
  baseurl_source: declared
  description: The Reviews API from Baltic Firms, for reviews.
  name: Baltic Firms Reviews API
  slug: balticfirms-eu-reviews-api
- baseURL: https://www.balticfirms.eu
  baseurl_source: declared
  description: The Stats API from Baltic Firms, for stats.
  name: Baltic Firms Stats API
  slug: balticfirms-eu-stats-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/balticfirms-eu/agentic-access/balticfirms-eu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/balticfirms-eu-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/balticfirms-eu/plans/balticfirms-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/balticfirms-eu-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/balticfirms-eu/rules/balticfirms-eu-rules.yml
  title: ''
  type: Spectral
  url: rules/balticfirms-eu-rules.yml
- group: design
  href: https://artifacts.apis.io/balticfirms-eu/json-ld/balticfirms-eu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/balticfirms-eu-context.jsonld
- group: design
  href: https://artifacts.apis.io/balticfirms-eu/vocabulary/balticfirms-eu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/balticfirms-eu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/balticfirms-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/balticfirms-eu/data-model/balticfirms-eu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/balticfirms-eu-data-model.yml
- group: design
  href: https://artifacts.apis.io/balticfirms-eu/errors/balticfirms-eu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/balticfirms-eu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/balticfirms-eu/conformance/balticfirms-eu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/balticfirms-eu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/balticfirms-eu/llms/balticfirms-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/balticfirms-eu-llms.txt
- group: build
  href: https://artifacts.apis.io/balticfirms-eu/mcp/balticfirms-eu-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/balticfirms-eu-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/balticfirms-eu/mcp/balticfirms-eu-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/balticfirms-eu-mcp.yml
- group: agent
  href: https://artifacts.apis.io/balticfirms-eu/well-known/balticfirms-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/balticfirms-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/balticfirms-eu/hosts/balticfirms-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/balticfirms-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/balticfirms-eu/vendors/balticfirms-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/balticfirms-eu-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.balticfirms.eu/en/press
- group: company
  title: ''
  type: Blog
  url: https://www.balticfirms.eu/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/balticfirms
- group: auth
  href: https://artifacts.apis.io/balticfirms-eu/authentication/balticfirms-eu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/balticfirms-eu-authentication.yml
- group: auth
  href: https://artifacts.apis.io/balticfirms-eu/security/balticfirms-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/balticfirms-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.balticfirms.eu/
- group: docs
  title: ''
  type: Documentation
  url: https://www.balticfirms.eu/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.balticfirms.eu/en/developers/api-reference
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.balticfirms.eu/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.balticfirms.eu/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.balticfirms.eu/en/developers/plans
created: '2026-12-12'
description: Baltic Firms provides a REST API delivering company registration data from the Lithuanian, Latvian and Estonian business registers. The service offers free access with an API key (100 requests per month) and paid plans for higher limits. It includes endpoints for searching companies, retrieving detailed records, and accessing historical filings. Documentation is available in multiple languages, and the API follows OpenAPI 3.1 specifications.
image: https://www.balticfirms.eu/og-image.jpg
jsonld:
- class_count: 39
  name: Balticfirms Eu Context
  property_count: 91
  slug: balticfirms-eu-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.balticfirms.eu requiring an API key.
  name: Baltic Firms MCP Server
  slug: balticfirms-eu-mcp-yml
modified: '2026-12-12'
name: Baltic Firms
nav: Providers
network: true
overview: 'Baltic Firms publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auth API, Companies API, Datasets API, and 4 more. Tagged areas include Company, Data, Baltic, and Registries.


  The Baltic Firms catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Baltic Firms'' developer surface includes engineering blog, authentication, documentation, API reference, pricing, and 21 more developer resources.'
plans:
- name: Baltic Firms Plans Pricing
  plan_count: 4
  slug: balticfirms-eu-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Baltic Firms API Rules
  rule_count: 53
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 6
  slug: balticfirms-eu-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.75
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 59.8
    developer_ergonomics: 32.0
    discoverability: 78.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Baltic Firms Authentication
  slug: balticfirms-eu-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Baltic Firms Domain Security
  slug: balticfirms-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: balticfirms-eu-get-full-company-profile
  slug: balticfirms-eu-get-full-company-profile
  url: https://artifacts.apis.io/balticfirms-eu/skills/balticfirms-eu-get-full-company-profile.md
slug: balticfirms-eu
tags:
- Company
- Data
- Baltic
- Registries
website: https://www.balticfirms.eu/
---
