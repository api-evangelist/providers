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
    cli: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://auth.corsair.dev
  baseurl_source: declared
  description: Corsair API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-15); not the provider's own document.
  name: Corsair API
  slug: corsair-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/corsair/plans/corsair-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corsair-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corsair/rules/corsair-rules.yml
  title: ''
  type: Spectral
  url: rules/corsair-rules.yml
- group: design
  href: https://artifacts.apis.io/corsair/json-ld/corsair-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/corsair-context.jsonld
- group: design
  href: https://artifacts.apis.io/corsair/vocabulary/corsair-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/corsair-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/corsair/data-model/corsair-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corsair-data-model.yml
- group: operate
  href: https://artifacts.apis.io/corsair/changelog/corsair-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/corsair-changelog.yml
- group: auth
  href: https://artifacts.apis.io/corsair/authentication/corsair-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corsair-authentication.yml
- group: design
  href: https://artifacts.apis.io/corsair/conformance/corsair-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corsair-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corsair/llms/corsair-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corsair-llms.txt
- group: other
  href: https://artifacts.apis.io/corsair/a2a/corsair-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/corsair-a2a.yml
- group: auth
  href: https://artifacts.apis.io/corsair/well-known/corsair-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corsair-www-security.txt
- group: auth
  href: https://artifacts.apis.io/corsair/well-known/corsair-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/corsair-security.txt
- group: agent
  href: https://artifacts.apis.io/corsair/well-known/corsair-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/corsair-well-known.yml
- group: other
  href: https://artifacts.apis.io/corsair/hosts/corsair-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corsair-hosts.yml
- group: other
  href: https://artifacts.apis.io/corsair/vendors/corsair-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corsair-vendors.yml
- group: build
  href: https://artifacts.apis.io/corsair/packages/corsair-packages.yml
  title: ''
  type: SDKs
  url: packages/corsair-packages.yml
- group: build
  href: https://artifacts.apis.io/corsair/packages/corsair-packages.yml
  title: ''
  type: Packages
  url: packages/corsair-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://corsair.dev/security
- group: start
  title: ''
  type: Sandbox
  url: https://hub.corsair.dev/console
- group: start
  title: ''
  type: Login
  url: https://hub.corsair.dev/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.corsair.dev/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.corsair.dev/quick-start
- group: auth
  href: https://artifacts.apis.io/corsair/security/corsair-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corsair-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corsair/security/corsair-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corsair-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corsair.dev
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corsair.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hub.corsair.dev
- group: commercial
  title: ''
  type: Pricing
  url: https://corsair.dev/pricing
- group: company
  title: ''
  type: Blog
  url: https://corsair.dev/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corsair.dev/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corsair.dev/terms-of-service
created: '2026-12-14'
description: Corsair provides an MCP (Multi-Connector Platform) gateway that lets AI agents and applications access a unified API for many integrations. It offers a searchable index of apps, skills, and use‑cases, enabling agents to retrieve data across services with a single endpoint. The platform includes developer tools, pricing plans, documentation, and open‑source components, aiming to simplify building AI‑driven workflows.
image: https://corsair.dev/og-image.png
json_schemas:
- name: GetOssPluginResponse
  property_count: 8
  slug: corsair-get-oss-plugin-response
- name: GetV1ErrorsResponse
  property_count: 8
  slug: corsair-get-v1-errors-response
- name: PostOssPluginResponse
  property_count: 8
  slug: corsair-post-oss-plugin-response
- name: PostTenantsResponse
  property_count: 8
  slug: corsair-post-tenants-response
- name: PostWebhooksRefDeliveriesIdRetryResponse
  property_count: 8
  slug: corsair-post-webhooks-ref-deliveries-id-retry-response
- name: PutAccessProdUsr8841Response
  property_count: 8
  slug: corsair-put-access-prod-usr8841-response
jsonld:
- class_count: 13
  name: Corsair Context
  property_count: 22
  slug: corsair-context
layout: provider
modified: '2026-12-14'
name: Corsair
nav: Providers
network: true
overview: 'Corsair is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Integration, Platform, and MCP.


  The Corsair catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Corsair''s developer surface includes changelog, authentication, sandbox, getting-started guide, documentation, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: Corsair Plans Pricing
  plan_count: 3
  slug: corsair-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Corsair API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: corsair-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.33
      facet: regulatory
      mean: 15.1
      score: 30.6
      weight: 0.15
    base: 45.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.63
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 58.1
    discoverability: 83.9
    operational_transparency: 23.8
  previous_composite: 47.6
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
    score: 30.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Corsair Authentication
  slug: corsair-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Corsair Domain Security
  slug: corsair-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Corsair Vulnerability Disclosure
  slug: corsair-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: corsair
tags:
- Company
- Artificial Intelligence
- Integration
- Platform
- MCP
website: https://www.corsair.dev
---
