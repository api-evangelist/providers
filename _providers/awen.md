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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 2
  name: Awen Agentic Access
  operation_count: 37
  slug: awen-agentic-access
  summary_line: 37 operations · 24 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.awen.ai/api/v1
  baseurl_source: declared
  description: Plans, billing status, plan-change quotes, checkout handoffs, billing portal, and opt-in autonomous billing mutations. Needs an Owner OAuth connection with `awen:billing`.
  name: Awen Billing API
  slug: awen-billing-api
- baseURL: https://app.awen.ai/api/v1
  baseurl_source: declared
  description: awen's agent and direct actions, which spend from the organisation's balance. Needs `awen:create`.
  name: Awen Create API
  slug: awen-create-api
- baseURL: https://app.awen.ai/api/v1
  baseurl_source: declared
  description: The API key the call is sent with. Works with any key; not an MCP tool.
  name: Awen Key API
  slug: awen-key-api
- baseURL: https://app.awen.ai/api/v1
  baseurl_source: declared
  description: Projects, conversations and the Drive. Needs `awen:write`.
  name: Awen Organise API
  slug: awen-organise-api
- baseURL: https://app.awen.ai/api/v1
  baseurl_source: declared
  description: Projects, conversations, files, lineage and turns. Needs `awen:read`.
  name: Awen Read API
  slug: awen-read-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/awen/capabilities/awen-capability-edges.yml
  title: Awen Business Capability Map
  type: CapabilityMap
  url: capabilities/awen-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/awen/agentic-access/awen-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/awen-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/awen/plans/awen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/awen-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/awen/rules/awen-rules.yml
  title: ''
  type: Spectral
  url: rules/awen-rules.yml
- group: design
  href: https://artifacts.apis.io/awen/json-ld/awen-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/awen-context.jsonld
- group: design
  href: https://artifacts.apis.io/awen/vocabulary/awen-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/awen-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/awen/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/awen/data-model/awen-data-model.yml
  title: ''
  type: DataModel
  url: data-model/awen-data-model.yml
- group: design
  href: https://artifacts.apis.io/awen/conventions/awen-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/awen-conventions.yml
- group: design
  href: https://artifacts.apis.io/awen/conventions/awen-conventions.yml
  title: ''
  type: Conventions
  url: conventions/awen-conventions.yml
- group: design
  href: https://artifacts.apis.io/awen/errors/awen-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/awen-problem-types.yml
- group: design
  href: https://artifacts.apis.io/awen/conformance/awen-conformance.yml
  title: ''
  type: Conformance
  url: conformance/awen-conformance.yml
- group: agent
  href: https://artifacts.apis.io/awen/llms/awen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/awen-llms.txt
- group: auth
  href: https://artifacts.apis.io/awen/well-known/awen-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/awen-security.txt
- group: agent
  href: https://artifacts.apis.io/awen/well-known/awen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/awen-well-known.yml
- group: other
  href: https://artifacts.apis.io/awen/hosts/awen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/awen-hosts.yml
- group: other
  href: https://artifacts.apis.io/awen/vendors/awen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/awen-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.awen.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://www.awen.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.awen.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.awen.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.awen.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.awen.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.awen.ai/api/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.awen.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.awen.ai/api/reference
- group: auth
  href: https://artifacts.apis.io/awen/scopes/awen-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/awen-scopes.yml
- group: auth
  href: https://artifacts.apis.io/awen/authentication/awen-authentication.yml
  title: ''
  type: Authentication
  url: authentication/awen-authentication.yml
- group: auth
  href: https://artifacts.apis.io/awen/security/awen-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/awen-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/awen/security/awen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/awen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.awen.ai/
created: '2026-12-10'
description: Awen is an AI-powered visual creation platform that transforms conversational prompts into images, videos, and narratives. Designed for creatives and teams, it enables rapid generation of design assets, advertising visuals, and storytelling media. Backed by Y Combinator and founded in 2024, Awen offers a free tier and paid plans with expanded model access, supporting collaborative workflows and scalable creative production.
image: https://www.awen.ai/opengraph-image
jsonld:
- class_count: 1
  name: Awen Context
  property_count: 8
  slug: awen-context
layout: provider
modified: '2026-12-10'
name: Awen
nav: Providers
network: true
overview: 'Awen publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Billing API, Create API, Key API, and 2 more. Tagged areas include Artificial Intelligence, Visual Creation, Creative Tools, Software-as-a-Service, and Y Combinator.


  The Awen catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Awen''s developer surface includes pricing, changelog, engineering blog, getting-started guide, documentation, API reference, authentication, and 24 more developer resources.'
plans:
- name: Awen Plans Pricing
  plan_count: 4
  slug: awen-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Awen API Rules
  rule_count: 64
  severity_counts:
    error: 62
    hint: 0
    info: 1
    warn: 1
  slug: awen-rules
scopes:
- name: Awen Scopes
  scope_count: 4
  slug: awen-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.45
  coverage:
    artifact_dirs: 26
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 59.0
    developer_ergonomics: 43.6
    discoverability: 83.9
    operational_transparency: 23.8
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Awen Authentication
  slug: awen-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Awen Domain Security
  slug: awen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Awen Vulnerability Disclosure
  slug: awen-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: awen-change-billing-plan
  slug: awen-change-billing-plan
  url: https://artifacts.apis.io/awen/skills/awen-change-billing-plan.md
- name: awen-organise-resources
  slug: awen-organise-resources
  url: https://artifacts.apis.io/awen/skills/awen-organise-resources.md
- name: awen-read-resource
  slug: awen-read-resource
  url: https://artifacts.apis.io/awen/skills/awen-read-resource.md
slug: awen
tags:
- Artificial Intelligence
- Visual Creation
- Creative Tools
- Software-as-a-Service
- Y Combinator
website: https://www.awen.ai/
---
