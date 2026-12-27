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
    consent_identity: signal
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
    pagination_ratio: na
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
  score: 37.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: NameSniper Agentic Access
  operation_count: 19
  slug: namesniper-pro-agentic-access
  summary_line: 19 operations · 15 acting
api_count: 1
apis:
- baseURL: https://namesniper.pro
  baseurl_source: declared
  description: Plan and usage information
  name: NameSniper Account API
  slug: namesniper-pro-account-api
- baseURL: https://namesniper.pro
  baseurl_source: declared
  description: Availability checks for names, domains, and social handles
  name: NameSniper Check API
  slug: namesniper-pro-check-api
- baseURL: https://namesniper.pro
  baseurl_source: declared
  description: AI name generation and alternatives
  name: NameSniper Generate API
  slug: namesniper-pro-generate-api
- baseURL: https://namesniper.pro
  baseurl_source: declared
  description: Watch handles and receive notifications
  name: NameSniper Monitoring API
  slug: namesniper-pro-monitoring-api
- baseURL: https://namesniper.pro
  baseurl_source: declared
  description: USPTO trademark screening
  name: NameSniper Trademark API
  slug: namesniper-pro-trademark-api
- baseURL: https://namesniper.pro
  baseurl_source: declared
  description: Manage webhook endpoints for monitoring events
  name: NameSniper Webhooks API
  slug: namesniper-pro-webhooks-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/namesniper-pro/capabilities/namesniper-pro-capability-edges.yml
  title: NameSniper Business Capability Map
  type: CapabilityMap
  url: capabilities/namesniper-pro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/namesniper-pro/agentic-access/namesniper-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/namesniper-pro-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/namesniper-pro/plans/namesniper-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/namesniper-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/namesniper-pro/rules/namesniper-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/namesniper-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/namesniper-pro/json-ld/namesniper-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/namesniper-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/namesniper-pro/vocabulary/namesniper-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/namesniper-pro-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/namesniper-pro/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/namesniper-pro/data-model/namesniper-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/namesniper-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/namesniper-pro/errors/namesniper-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/namesniper-pro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/namesniper-pro/conformance/namesniper-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/namesniper-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/namesniper-pro/llms/namesniper-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/namesniper-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/namesniper-pro/mcp/namesniper-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/namesniper-pro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/namesniper-pro/well-known/namesniper-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/namesniper-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/namesniper-pro/hosts/namesniper-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/namesniper-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/namesniper-pro/vendors/namesniper-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/namesniper-pro-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://namesniper.pro/telegram/usernames/news
- group: start
  title: ''
  type: Login
  url: https://namesniper.pro/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/NameSniperPro
- group: auth
  href: https://artifacts.apis.io/namesniper-pro/authentication/namesniper-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/namesniper-pro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/namesniper-pro/security/namesniper-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/namesniper-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://namesniper.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://namesniper.pro/docs
- group: docs
  title: ''
  type: APIReference
  url: https://namesniper.pro/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://namesniper.pro/pricing
- group: company
  title: ''
  type: Blog
  url: https://namesniper.pro/blog
- group: company
  title: ''
  type: About
  url: https://namesniper.pro/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://namesniper.pro/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://namesniper.pro/terms
created: '2026-11-19'
description: NameSniper provides a username checker and handle monitor platform that scans across major social networks and domain extensions. Users can check availability, set watches for taken handles, and receive alerts when names drop. The service also offers Telegram auction alerts, AI name generation, brand scoring, and optional trademark screening, all accessible via a REST API and MCP server for developers.
image: https://namesniper.pro/og/default.png
json_schemas:
- name: BrandScore
  property_count: 7
  slug: namesniper-pro-brand-score
- name: GeneratedName
  property_count: 6
  slug: namesniper-pro-generated-name
- name: TLD
  property_count: 0
  slug: namesniper-pro-tld
- name: TrademarkCheckResponse
  property_count: 6
  slug: namesniper-pro-trademark-check-response
- name: Watch
  property_count: 9
  slug: namesniper-pro-watch
- name: WebhookWithSecret
  property_count: 6
  slug: namesniper-pro-webhook-with-secret
jsonld:
- class_count: 28
  name: Namesniper Pro Context
  property_count: 91
  slug: namesniper-pro-context
layout: provider
mcp_servers:
- description: Remote MCP server at namesniper.pro requiring an API key.
  name: NameSniper MCP Server
  slug: namesniper-pro-mcp-yml
modified: '2026-11-19'
name: NameSniper
nav: Providers
network: true
overview: 'NameSniper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Check API, Generate API, and 3 more. Tagged areas include Company, Username Checker, Handle Monitor, Social Media, and Domain Search.


  The NameSniper catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NameSniper''s developer surface includes authentication, documentation, API reference, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: NameSniper Plans Pricing
  plan_count: 6
  slug: namesniper-pro-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: NameSniper API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: namesniper-pro-rules
score:
  band: developing
  composite: 50.9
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
    base: 50.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.86
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 74.2
    developer_ergonomics: 32.0
    discoverability: 86.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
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
  name: NameSniper Authentication
  slug: namesniper-pro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NameSniper Domain Security
  slug: namesniper-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: namesniper-pro-check-comprehensive
  slug: namesniper-pro-check-comprehensive
  url: https://artifacts.apis.io/namesniper-pro/skills/namesniper-pro-check-comprehensive.md
- name: namesniper-pro-generate-brand-workflow
  slug: namesniper-pro-generate-brand-workflow
  url: https://artifacts.apis.io/namesniper-pro/skills/namesniper-pro-generate-brand-workflow.md
slug: namesniper-pro
tags:
- Company
- Username Checker
- Handle Monitor
- Social Media
- Domain Search
website: https://namesniper.pro/
---
