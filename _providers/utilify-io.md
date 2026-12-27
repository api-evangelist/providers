---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Utilify Agentic Access
  operation_count: 6
  slug: utilify-io-agentic-access
  summary_line: 6 operations · 1 acting
api_count: 1
apis:
- baseURL: https://utilify.io
  baseurl_source: declared
  description: The Checklist API from Utilify, for checklist.
  name: Utilify Checklist API
  slug: utilify-io-checklist-api
- baseURL: https://utilify.io
  baseurl_source: declared
  description: The Health API from Utilify, for health.
  name: Utilify Health API
  slug: utilify-io-health-api
- baseURL: https://utilify.io
  baseurl_source: declared
  description: The Promotions API from Utilify, for promotions.
  name: Utilify Promotions API
  slug: utilify-io-promotions-api
- baseURL: https://utilify.io
  baseurl_source: declared
  description: The Providers API from Utilify, for providers.
  name: Utilify Providers API
  slug: utilify-io-providers-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/utilify-io/agentic-access/utilify-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/utilify-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/utilify-io/plans/utilify-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/utilify-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/utilify-io/rules/utilify-io-rules.yml
  title: ''
  type: Spectral
  url: rules/utilify-io-rules.yml
- group: design
  href: https://artifacts.apis.io/utilify-io/json-ld/utilify-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/utilify-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/utilify-io/vocabulary/utilify-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/utilify-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/utilify-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/utilify-io/data-model/utilify-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/utilify-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/utilify-io/authentication/utilify-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/utilify-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/utilify-io/errors/utilify-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/utilify-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/utilify-io/conformance/utilify-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/utilify-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/utilify-io/llms/utilify-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utilify-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/utilify-io/mcp/utilify-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/utilify-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/utilify-io/well-known/utilify-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/utilify-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/utilify-io/hosts/utilify-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/utilify-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/utilify-io/vendors/utilify-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/utilify-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://utilify.io/press
- group: start
  title: ''
  type: GettingStarted
  url: https://utilify.io/moving-to-texas/utilities-setup
- group: auth
  href: https://artifacts.apis.io/utilify-io/security/utilify-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utilify-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utilify.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://utilify.io/developers
- group: docs
  title: ''
  type: Documentation
  url: https://utilify.io/mcp-docs
- group: docs
  title: ''
  type: APIReference
  url: https://utilify.io/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://utilify.io/help
- group: company
  title: ''
  type: Blog
  url: https://utilify.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/utilify-io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://utilify.io/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utilify.io/privacy.html
created: '2026-11-27'
description: Utilify is a Texas‑focused utility comparison platform that helps residents moving to Texas quickly discover and compare electricity, internet, gas, water, and trash providers. By entering a ZIP code, users receive a curated list of plans with pricing, enabling direct sign‑up or a concierge service for hands‑on setup. Utilify operates as a limited liability company and offers a free comparison tool plus paid concierge assistance for seamless utility onboarding.
image: https://utilify.io/public/og-default.jpg?v=7ed1febd
json_schemas:
- name: ChecklistResponse
  property_count: 1
  slug: utilify-io-checklist-response
- name: ComparisonResponse
  property_count: 1
  slug: utilify-io-comparison-response
- name: PromotionsResponse
  property_count: 2
  slug: utilify-io-promotions-response
- name: ProviderDetail
  property_count: 1
  slug: utilify-io-provider-detail
- name: SearchResponse
  property_count: 1
  slug: utilify-io-search-response
jsonld:
- class_count: 13
  name: Utilify Io Context
  property_count: 44
  slug: utilify-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at utilify.io.
  name: Utilify MCP Server
  slug: utilify-io-mcp-yml
modified: '2026-11-27'
name: Utilify
nav: Providers
network: true
overview: 'Utilify publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Checklist API, Health API, Promotions API, and 1 more. Tagged areas include Company, Utilities, Comparison, and Texas.


  The Utilify catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Utilify''s developer surface includes authentication, getting-started guide, documentation, API reference, support, engineering blog, and 21 more developer resources.'
plans:
- name: Utilify Plans Pricing
  plan_count: 1
  slug: utilify-io-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Utilify API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: utilify-io-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 13.2
      score: 16.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.88
  coverage:
    artifact_dirs: 23
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 67.0
    developer_ergonomics: 62.1
    discoverability: 68.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Utilify Authentication
  slug: utilify-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Utilify Domain Security
  slug: utilify-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: search-providers
  slug: utilify-io-searchProviders
  url: https://artifacts.apis.io/utilify-io/skills/utilify-io-searchProviders.md
slug: utilify-io
tags:
- Company
- Utilities
- Comparison
- Texas
website: https://utilify.io/
---
