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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Clerion Agentic Access
  operation_count: 4
  slug: getclerion-com-agentic-access
  summary_line: 4 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.getclerion.com
  baseurl_source: declared
  description: Mark a release so the Errors page and the briefing can compare the 24 hours before with the 24 hours after.
  name: Clerion Deploys API
  slug: getclerion-com-deploys-api
- baseURL: https://api.getclerion.com
  baseurl_source: declared
  description: OAuth 2.1 metadata for MCP clients (RFC 9728, RFC 8414).
  name: Clerion Discovery API
  slug: getclerion-com-discovery-api
- baseURL: https://api.getclerion.com
  baseurl_source: declared
  description: 'Model Context Protocol over Streamable HTTP: 26 read-only analytics tools plus clerion_connect_site.'
  name: Clerion MCP API
  slug: getclerion-com-mcp-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/getclerion-com/capabilities/getclerion-com-capability-edges.yml
  title: Clerion Business Capability Map
  type: CapabilityMap
  url: capabilities/getclerion-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getclerion-com/agentic-access/getclerion-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getclerion-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getclerion-com/plans/getclerion-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getclerion-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getclerion-com/rules/getclerion-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getclerion-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getclerion-com/json-ld/getclerion-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getclerion-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getclerion-com/vocabulary/getclerion-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getclerion-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getclerion-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getclerion-com/data-model/getclerion-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getclerion-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getclerion-com/changelog/getclerion-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getclerion-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getclerion.com/security
- group: design
  href: https://artifacts.apis.io/getclerion-com/errors/getclerion-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getclerion-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getclerion-com/conformance/getclerion-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getclerion-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getclerion-com/llms/getclerion-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getclerion-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/getclerion-com/well-known/getclerion-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getclerion-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getclerion-com/hosts/getclerion-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getclerion-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getclerion.com/terms
- group: auth
  title: ''
  type: Security
  url: https://getclerion.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getclerion.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://getclerion.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://getclerion.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/getclerion-com/scopes/getclerion-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getclerion-com-scopes.yml
- group: auth
  href: https://artifacts.apis.io/getclerion-com/authentication/getclerion-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getclerion-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getclerion-com/security/getclerion-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getclerion-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getclerion-com/security/getclerion-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getclerion-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getclerion-com/security/getclerion-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getclerion-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getclerion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://getclerion.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://getclerion.com/docs/quickstart
- group: operate
  title: ''
  type: Support
  url: https://getclerion.com/help
- group: company
  title: ''
  type: Blog
  url: https://getclerion.com/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://getclerion.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.getclerion.com/signup
created: '2026-11-09'
description: Clerion provides website intelligence for AI founders, offering insights into AI traffic, revenue sources, custom events, and error intelligence. Their platform aggregates data from various analytics tools to deliver actionable briefings and signals, helping founders understand how AI assistants interact with their sites and optimize performance.
image: https://getclerion.com/brand/og.png?v=10
json_schemas:
- name: DeployInput
  property_count: 3
  slug: getclerion-com-deploy-input
- name: DeployResponse
  property_count: 2
  slug: getclerion-com-deploy-response
- name: JsonRpcRequest
  property_count: 4
  slug: getclerion-com-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: getclerion-com-json-rpc-response
jsonld:
- class_count: 5
  name: Getclerion Com Context
  property_count: 12
  slug: getclerion-com-context
layout: provider
modified: '2026-11-09'
name: Clerion
nav: Providers
network: true
overview: 'Clerion publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Deploys API, Discovery API, and MCP API. Tagged areas include Artificial Intelligence, Analytics, Website Intelligence, Founders, and Marketing.


  The Clerion catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Clerion''s developer surface includes changelog, API reference, authentication, documentation, getting-started guide, support, engineering blog, and 25 more developer resources.'
plans:
- name: Clerion Plans Pricing
  plan_count: 1
  slug: getclerion-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Clerion API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: getclerion-com-rules
scopes:
- name: Clerion Scopes
  scope_count: 1
  slug: getclerion-com-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 56.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.99
      facet: regulatory
      mean: 15.1
      score: 41.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.52
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 71.3
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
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
    score: 41.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getclerion-com/getclerion-com-2026-12-08T212035.png
security:
- kind: authentication
  name: Clerion Authentication
  slug: getclerion-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Clerion Domain Security
  slug: getclerion-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Clerion Vulnerability Disclosure
  slug: getclerion-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Clerion Trust Center
  slug: getclerion-com-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: deploy
  slug: getclerion-com-deploy
  url: https://artifacts.apis.io/getclerion-com/skills/getclerion-com-deploy.md
slug: getclerion-com
tags:
- Artificial Intelligence
- Analytics
- Website Intelligence
- Founders
- Marketing
website: https://getclerion.com/
---
