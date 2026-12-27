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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for Notipo enabling creation of posts, sync triggers, and management of connections. Documentation at https://notipo.com/docs/api/introduction.
  name: Notipo API
  slug: notipo-api
- baseURL: https://app.notipo.com
  baseurl_source: declared
  description: 'Notipo API as documented publicly: 15 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Notipo API
  slug: notipo-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/notipo-com/plans/notipo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notipo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/notipo-com/rules/notipo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/notipo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/notipo-com/json-ld/notipo-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/notipo-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/notipo-com/vocabulary/notipo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/notipo-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/notipo-com/data-model/notipo-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/notipo-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/notipo-com/cli/notipo-com-cli.yml
  title: ''
  type: CLI
  url: cli/notipo-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/notipo-com/authentication/notipo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notipo-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/notipo-com/conformance/notipo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notipo-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/notipo-com/hosts/notipo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notipo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/notipo-com/vendors/notipo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notipo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notipo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notipo.com/privacy
- group: start
  title: ''
  type: Login
  url: https://app.notipo.com/auth/login
- group: docs
  title: ''
  type: Documentation
  url: https://notipo.com/docs
- group: company
  title: ''
  type: Blog
  url: https://notipo.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://notipo.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/notipo-com/security/notipo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notipo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notipo.com/
coverage:
  checked: '2026-11-19'
  detail: Documentation is public HTML but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://notipo.com/docs/api/introduction
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Notipo provides a platform that enables AI agents to publish content directly to WordPress sites without needing a WordPress plugin. It offers integrations with popular AI models like Claude, ChatGPT, and tools such as n8n, Zapier, and Make. Users can leverage a CLI, REST API, and MCP server to automate markdown conversion, image handling, SEO optimization, and publishing via the native WordPress REST API. The service includes a free tier, detailed documentation, and a focus on seamless AI-driven content workflows.
image: https://notipo.com/og.png
json_schemas:
- name: PostApiAuthLoginRequest
  property_count: 2
  slug: notipo-com-post-api-auth-login-request
- name: PostApiAuthLoginResponse
  property_count: 1
  slug: notipo-com-post-api-auth-login-response
- name: PostApiPostsCreateRequest
  property_count: 8
  slug: notipo-com-post-api-posts-create-request
- name: PostApiPostsRequest
  property_count: 2
  slug: notipo-com-post-api-posts-request
- name: PostApiPostsResponse
  property_count: 2
  slug: notipo-com-post-api-posts-response
jsonld:
- class_count: 5
  name: Notipo Com Context
  property_count: 11
  slug: notipo-com-context
layout: provider
modified: '2026-11-19'
name: Notipo
nav: Providers
network: true
overview: 'Notipo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, WordPress, Publishing, Automation, and Integration.


  The Notipo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Notipo''s developer surface includes CLI, authentication, documentation, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: Notipo Plans Pricing
  plan_count: 2
  slug: notipo-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Notipo API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: notipo-com-rules
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 34.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.6
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Notipo Authentication
  slug: notipo-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Notipo Domain Security
  slug: notipo-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: notipo-com
tags:
- Artificial Intelligence
- WordPress
- Publishing
- Automation
- Integration
website: https://notipo.com/
---
