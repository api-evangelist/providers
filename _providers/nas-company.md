---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: near-conformant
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
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Nas Agentic Access
  operation_count: 17
  slug: nas-company-agentic-access
  summary_line: 17 operations · 1 acting
api_count: 1
apis:
- baseURL: https://nas.com
  baseurl_source: declared
  description: Public machine-readable resources for AI assistants, crawlers, and agents.
  name: Nas AI discovery API
  slug: nas-company-ai-discovery-api
- baseURL: https://nas.com
  baseurl_source: declared
  description: Public developer and integration guidance without private API contracts.
  name: Nas Developer discovery API
  slug: nas-company-developer-discovery-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/nas-company/agentic-access/nas-company-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nas-company-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nas-company/plans/nas-company-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nas-company-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nas-company/rules/nas-company-rules.yml
  title: ''
  type: Spectral
  url: rules/nas-company-rules.yml
- group: design
  href: https://artifacts.apis.io/nas-company/json-ld/nas-company-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nas-company-context.jsonld
- group: design
  href: https://artifacts.apis.io/nas-company/vocabulary/nas-company-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nas-company-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nas-company/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nas-company/data-model/nas-company-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nas-company-data-model.yml
- group: design
  href: https://artifacts.apis.io/nas-company/conventions/nas-company-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/nas-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/nas-company/conventions/nas-company-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nas-company-conventions.yml
- group: design
  href: https://artifacts.apis.io/nas-company/errors/nas-company-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nas-company-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nas-company/conformance/nas-company-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nas-company-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nas-company/llms/nas-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nas-company-llms.txt
- group: other
  href: https://artifacts.apis.io/nas-company/a2a/nas-company-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/nas-company-a2a.yml
- group: auth
  href: https://artifacts.apis.io/nas-company/well-known/nas-company-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nas-company-help-security.txt
- group: agent
  href: https://artifacts.apis.io/nas-company/well-known/nas-company-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nas-company-well-known.yml
- group: other
  href: https://artifacts.apis.io/nas-company/hosts/nas-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nas-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/nas-company/vendors/nas-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nas-company-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nas.com/privacy
- group: start
  title: ''
  type: Login
  url: https://nas.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://help.nas.com/en/articles/6768649-nas-com-payout-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.nas.com/
- group: docs
  title: ''
  type: APIReference
  url: https://nas.com/developers
- group: auth
  href: https://artifacts.apis.io/nas-company/scopes/nas-company-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/nas-company-scopes.yml
- group: auth
  href: https://artifacts.apis.io/nas-company/authentication/nas-company-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nas-company-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nas-company/security/nas-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nas-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nas.com/
created: '2026-12-23'
description: Nas provides AI marketing agents that analyze business data, monitor markets, and manage ad campaigns. Their platform offers dedicated creative professionals, a suite of specialized agents such as Marketing Brain, Meta Ads, Google Ads, Reputation Monitor, Social Monitor, AI SEO, Booking, and Content Producers. Targeted at CMOs, clinics, and solopreneurs, Nas helps businesses grow with automated marketing and analytics solutions.
image: https://framerusercontent.com/assets/GjzAsWAI9l0h62HcV9D2B4KNIho.jpg
json_schemas:
- name: AgentCard
  property_count: 18
  slug: nas-company-agent-card
- name: AgentModeDiscovery
  property_count: 8
  slug: nas-company-agent-mode-discovery
- name: McpJsonRpcResponse
  property_count: 4
  slug: nas-company-mcp-json-rpc-response
- name: McpServerCard
  property_count: 15
  slug: nas-company-mcp-server-card
- name: OAuthProtectedResourceMetadata
  property_count: 6
  slug: nas-company-oauth-protected-resource-metadata
- name: PublicPageCatalog
  property_count: 7
  slug: nas-company-public-page-catalog
jsonld:
- class_count: 13
  name: Nas Company Context
  property_count: 74
  slug: nas-company-context
layout: provider
modified: '2026-12-23'
name: Nas
nav: Providers
network: true
overview: 'Nas publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: AI discovery API and Developer discovery API. Tagged areas include Company, Artificial Intelligence, Marketing, Automation, and Software-as-a-Service.


  The Nas catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nas'' developer surface includes getting-started guide, documentation, API reference, authentication, and 22 more developer resources.'
plans:
- name: Nas Plans Pricing
  plan_count: 3
  slug: nas-company-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Nas API Rules
  rule_count: 61
  severity_counts:
    error: 57
    hint: 0
    info: 3
    warn: 1
  slug: nas-company-rules
scopes:
- name: Nas Scopes
  scope_count: 6
  slug: nas-company-scopes
  summary_line: 6 scopes · authorizationCode
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.22
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 67.1
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 9.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Nas Authentication
  slug: nas-company-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Nas Domain Security
  slug: nas-company-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: nas-company-developer-discovery
  slug: nas-company-developer-discovery
  url: https://artifacts.apis.io/nas-company/skills/nas-company-developer-discovery.md
slug: nas-company
tags:
- Company
- Artificial Intelligence
- Marketing
- Automation
- Software-as-a-Service
website: https://nas.com/
---
