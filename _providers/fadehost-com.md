---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: signal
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
  score: 17.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for FadeHost services, including game server hosting and bot hosting.
  name: FadeHost API
  slug: fadehost-api
- baseURL: https://api.fadehost.com
  baseurl_source: declared
  description: 'FadeHost API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: FadeHost API
  slug: fadehost-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/fadehost-com/plans/fadehost-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fadehost-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fadehost-com/rules/fadehost-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fadehost-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fadehost-com/json-ld/fadehost-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fadehost-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fadehost-com/vocabulary/fadehost-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fadehost-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fadehost-com/data-model/fadehost-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fadehost-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/fadehost-com/cli/fadehost-com-cli.yml
  title: ''
  type: CLI
  url: cli/fadehost-com-cli.yml
- group: design
  href: https://artifacts.apis.io/fadehost-com/conformance/fadehost-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fadehost-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fadehost-com/llms/fadehost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fadehost-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fadehost-com/hosts/fadehost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fadehost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fadehost-com/vendors/fadehost-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fadehost-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fadehost.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fadehost.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://fadehost.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://laplace.fadehost.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FadeHost
- group: company
  title: ''
  type: Blog
  url: https://fadehost.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fadehost.com/
- group: auth
  href: https://artifacts.apis.io/fadehost-com/security/fadehost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fadehost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fadehost.com/
coverage:
  checked: '2026-11-07'
  detail: Documentation is public HTML but no OpenAPI, AsyncAPI, GraphQL, or gRPC contracts were found.
  evidence:
  - status: 200
    url: https://fadehost.com/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: FadeHost provides Minecraft and other game server hosting, Discord and Telegram bot hosting, app hosting, managed databases, and VPS services. Founded in 2011, it offers a free tier with 256 MB RAM and 3 GB disk, unlimited servers on a shared RAM pool, DDoS protection, and a unified control panel. Customers can scale with paid plans, and the platform includes integrations for Discord, Telegram, and popular game servers.
image: https://fadehost.com/og-home.png
json_schemas:
- name: GetApiVisitsResponse
  property_count: 2
  slug: fadehost-com-get-api-visits-response
- name: GetHealthResponse
  property_count: 1
  slug: fadehost-com-get-health-response
- name: PostApiEchoRequest
  property_count: 1
  slug: fadehost-com-post-api-echo-request
- name: PostApiEchoResponse
  property_count: 1
  slug: fadehost-com-post-api-echo-response
jsonld:
- class_count: 4
  name: Fadehost Com Context
  property_count: 4
  slug: fadehost-com-context
layout: provider
modified: '2026-11-07'
name: FadeHost
nav: Providers
network: true
overview: 'FadeHost is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hosting, Gaming, Minecraft, and Cloud.


  The FadeHost catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FadeHost''s developer surface includes CLI, pricing, engineering blog, documentation, and 15 more developer resources.'
plans:
- name: FadeHost Plans Pricing
  plan_count: 5
  slug: fadehost-com-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: FadeHost API Rules
  rule_count: 40
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 1
  slug: fadehost-com-rules
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 31.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.6
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FadeHost Domain Security
  slug: fadehost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fadehost-com
tags:
- Company
- Hosting
- Gaming
- Minecraft
- Cloud
website: https://fadehost.com/
---
