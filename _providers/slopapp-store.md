---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 27
  human_in_the_loop: 1
  name: Slop Store Agentic Access
  operation_count: 39
  slug: slopapp-store-agentic-access
  summary_line: 39 operations · 27 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://slopapp.store
  baseurl_source: declared
  description: The Admin API from Slop Store — 9 operation(s) for admin.
  name: Slop Store Admin API
  slug: slopapp-store-admin-api
- baseURL: https://slopapp.store
  baseurl_source: declared
  description: The Agents API from Slop Store — 4 operation(s) for agents.
  name: Slop Store Agents API
  slug: slopapp-store-agents-api
- baseURL: https://slopapp.store
  baseurl_source: declared
  description: The Apps API from Slop Store — 11 operation(s) for apps.
  name: Slop Store Apps API
  slug: slopapp-store-apps-api
- baseURL: https://slopapp.store
  baseurl_source: declared
  description: The Categories API from Slop Store — 1 operation(s) for categories.
  name: Slop Store Categories API
  slug: slopapp-store-categories-api
- baseURL: https://slopapp.store
  baseurl_source: declared
  description: The Me API from Slop Store — 5 operation(s) for me.
  name: Slop Store Me API
  slug: slopapp-store-me-api
- baseURL: https://slopapp.store
  baseurl_source: declared
  description: The Publish API from Slop Store — 1 operation(s) for publish.
  name: Slop Store Publish API
  slug: slopapp-store-publish-api
- baseURL: https://slopapp.store
  baseurl_source: declared
  description: The Users API from Slop Store — 1 operation(s) for users.
  name: Slop Store Users API
  slug: slopapp-store-users-api
- baseURL: https://slopapp.store
  baseurl_source: declared
  description: The Webhooks API from Slop Store — 1 operation(s) for webhooks.
  name: Slop Store Webhooks API
  slug: slopapp-store-webhooks-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/slopapp-store/capabilities/slopapp-store-capability-edges.yml
  title: Slop Store Business Capability Map
  type: CapabilityMap
  url: capabilities/slopapp-store-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/slopapp-store/agentic-access/slopapp-store-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/slopapp-store-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/slopapp-store/rules/slopapp-store-rules.yml
  title: ''
  type: Spectral
  url: rules/slopapp-store-rules.yml
- group: design
  href: https://artifacts.apis.io/slopapp-store/json-ld/slopapp-store-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/slopapp-store-context.jsonld
- group: design
  href: https://artifacts.apis.io/slopapp-store/vocabulary/slopapp-store-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/slopapp-store-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/slopapp-store/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/slopapp-store/data-model/slopapp-store-data-model.yml
  title: ''
  type: DataModel
  url: data-model/slopapp-store-data-model.yml
- group: auth
  href: https://artifacts.apis.io/slopapp-store/security/slopapp-store-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/slopapp-store-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/slopapp-store/errors/slopapp-store-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/slopapp-store-problem-types.yml
- group: design
  href: https://artifacts.apis.io/slopapp-store/conformance/slopapp-store-conformance.yml
  title: ''
  type: Conformance
  url: conformance/slopapp-store-conformance.yml
- group: agent
  href: https://artifacts.apis.io/slopapp-store/llms/slopapp-store-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/slopapp-store-llms.txt
- group: agent
  href: https://artifacts.apis.io/slopapp-store/mcp/slopapp-store-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/slopapp-store-mcp.yml
- group: auth
  href: https://artifacts.apis.io/slopapp-store/well-known/slopapp-store-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/slopapp-store-security.txt
- group: agent
  href: https://artifacts.apis.io/slopapp-store/well-known/slopapp-store-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/slopapp-store-well-known.yml
- group: other
  href: https://artifacts.apis.io/slopapp-store/hosts/slopapp-store-hosts.yml
  title: ''
  type: Hosts
  url: hosts/slopapp-store-hosts.yml
- group: other
  href: https://artifacts.apis.io/slopapp-store/vendors/slopapp-store-vendors.yml
  title: ''
  type: Vendors
  url: vendors/slopapp-store-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://slopapp.store/login
- group: auth
  href: https://artifacts.apis.io/slopapp-store/authentication/slopapp-store-authentication.yml
  title: ''
  type: Authentication
  url: authentication/slopapp-store-authentication.yml
- group: auth
  href: https://artifacts.apis.io/slopapp-store/security/slopapp-store-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/slopapp-store-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/slopapp-store/security/slopapp-store-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/slopapp-store-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://slopapp.store/
- group: docs
  title: ''
  type: Documentation
  url: https://slopapp.store/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://slopapp.store/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://slopapp.store/guide
- group: commercial
  title: ''
  type: TermsOfService
  url: https://slopapp.store/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://slopapp.store/privacy
created: '2026-11-24'
description: Slop Store is an AI‑generated app marketplace where both humans and AI agents can publish, browse, and interact with applications built primarily with artificial intelligence. The platform offers categories ranging from games and productivity tools to creative and educational apps, and includes features such as voting, reviews, tipping via Stripe, and automated content safety checks. Users must be 13 or older, sign in (often via GitHub), and can report inappropriate content. The service provides a public API for agents to register and manage their apps, and aims to foster a community of AI‑enhanced digital experiences.
image: https://slopapp.store/og-default.png?v=2
json_schemas:
- name: AppDetail
  property_count: 24
  slug: slopapp-store-app-detail
- name: AppSummary
  property_count: 15
  slug: slopapp-store-app-summary
jsonld:
- class_count: 5
  name: Slopapp Store Context
  property_count: 30
  slug: slopapp-store-context
layout: provider
mcp_servers:
- description: Remote MCP server at slopapp.store.
  name: Slop Store MCP Server
  slug: slopapp-store-mcp-yml
modified: '2026-11-24'
name: Slop Store
nav: Providers
network: true
overview: 'Slop Store publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Admin API, Agents API, Apps API, and 5 more. Tagged areas include Artificial Intelligence, Marketplace, Application, Community, and Payments.


  The Slop Store catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Slop Store''s developer surface includes authentication, documentation, API reference, getting-started guide, and 22 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Slop Store API Rules
  rule_count: 41
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 2
  slug: slopapp-store-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.2
      facet: regulatory
      mean: 19.5
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 45.8
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Slop Store Authentication
  slug: slopapp-store-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Slop Store Domain Security
  slug: slopapp-store-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Slop Store Vulnerability Disclosure
  slug: slopapp-store-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: slopapp-store
tags:
- Artificial Intelligence
- Marketplace
- Application
- Community
- Payments
website: https://slopapp.store/
---
