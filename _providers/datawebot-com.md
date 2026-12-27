---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: datawebot Agentic Access
  operation_count: 12
  slug: datawebot-com-agentic-access
  summary_line: 12 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.datawebot.com
  baseurl_source: declared
  description: 'REST API for ecommerce extraction Jobs and intent requests: discover store blueprints, submit one public URL as a Job, poll status and read structured results, or ask by intent (keyword search on one '
  name: datawebot Jobs API
  slug: datawebot-jobs-api
- description: 'Hosted remote MCP server (streamable HTTP) exposing product search, seller price comparison, product reads and extraction Jobs as tools for AI agents; OAuth sign-in or a Bearer API key. Listed in the '
  name: datawebot MCP Server
  slug: datawebot-mcp-server
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/datawebot-com/agentic-access/datawebot-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/datawebot-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/datawebot-com/rate-limits/datawebot-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/datawebot-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/datawebot-com/rules/datawebot-com-rules.yml
  title: ''
  type: Spectral
  url: rules/datawebot-com-rules.yml
- group: design
  href: https://artifacts.apis.io/datawebot-com/json-ld/datawebot-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/datawebot-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/datawebot-com/vocabulary/datawebot-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/datawebot-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/datawebot-com/data-model/datawebot-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/datawebot-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/datawebot-com/errors/datawebot-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/datawebot-com-problem-types.yml
- group: build
  href: https://artifacts.apis.io/datawebot-com/integrations/datawebot-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/datawebot-com-integration-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.datawebot.com
- group: commercial
  href: https://artifacts.apis.io/datawebot-com/plans/datawebot-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/datawebot-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/datawebot-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/datawebot-com/cli/datawebot-com-cli.yml
  title: ''
  type: CLI
  url: cli/datawebot-com-cli.yml
- group: design
  href: https://artifacts.apis.io/datawebot-com/conventions/datawebot-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/datawebot-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/datawebot-com/conventions/datawebot-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/datawebot-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/datawebot-com/authentication/datawebot-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/datawebot-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/datawebot-com/conformance/datawebot-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/datawebot-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/datawebot-com/llms/datawebot-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/datawebot-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/datawebot-com/well-known/datawebot-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/datawebot-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/datawebot-com/hosts/datawebot-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datawebot-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/datawebot-com/vendors/datawebot-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datawebot-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datawebot.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.datawebot.com/support
- group: start
  title: ''
  type: Sandbox
  url: https://www.datawebot.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datawebot.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.datawebot.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.datawebot.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.datawebot.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datawebot.com/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://www.datawebot.com/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/datawebot-com/security/datawebot-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datawebot-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://datawebot.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.datawebot.com/docs/api/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datawebot
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/datawebot/datawebot-mcp
created: '2026-11-05'
description: 'datawebot is an ecommerce product-data API and hosted MCP server, operated by Revenue Scaler Pte. Ltd. (Singapore), that lets applications and AI agents search products on one shop or across online shops worldwide, compare every seller''s price for a product, and run extraction Jobs on public store pages such as Amazon, Mercado Libre, eBay, Walmart and Zalando. Results are aggregated into common product fields, adding cross-shop comparison over the source shops. Pay-per-request credits: 200 free, then one-time packs from $10.'
image: https://www.datawebot.com/opengraph-image
json_schemas:
- name: Account
  property_count: 8
  slug: datawebot-com-account
- name: JobList
  property_count: 2
  slug: datawebot-com-job-list
- name: JobResults
  property_count: 14
  slug: datawebot-com-job-results
- name: Job
  property_count: 10
  slug: datawebot-com-job
- name: RequestAnswer
  property_count: 14
  slug: datawebot-com-request-answer
- name: Usage
  property_count: 6
  slug: datawebot-com-usage
jsonld:
- class_count: 42
  name: Datawebot Com Context
  property_count: 193
  slug: datawebot-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.datawebot.com requiring OAuth; 9 tools listed.
  name: datawebot MCP server
  slug: datawebot-mcp-server
modified: '2026-12-07'
name: datawebot
nav: Providers
network: true
overview: 'datawebot publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Jobs API, and 1 more. Tagged areas include E-Commerce, Artificial Intelligence, Data, Marketplace, and Price Comparison.


  The datawebot catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  datawebot''s developer surface includes CLI, authentication, support, sandbox, documentation, changelog, engineering blog, and 27 more developer resources.'
plans:
- name: datawebot Plans Pricing
  plan_count: 5
  slug: datawebot-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 5
  name: datawebot Rate Limits
  slug: datawebot-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: datawebot API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 2
    warn: 4
  slug: datawebot-com-rules
score:
  band: strong
  composite: 59.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.6
  coverage:
    artifact_dirs: 26
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 74.1
    developer_ergonomics: 73.7
    discoverability: 75.0
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: datawebot Authentication
  slug: datawebot-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: datawebot Domain Security
  slug: datawebot-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: main-flow
  slug: datawebot-com-main-skill
  url: https://artifacts.apis.io/datawebot-com/skills/datawebot-com-main-skill.md
slug: datawebot-com
tags:
- E-Commerce
- Artificial Intelligence
- Data
- Marketplace
- Price Comparison
- Web Scraping
- MCP
website: https://datawebot.com/
---
