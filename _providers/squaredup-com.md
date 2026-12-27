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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic API for Squaredup observability platform.
  name: Squaredup API
  slug: squaredup-api
- description: 'squaredup-com API as documented publicly: 20 operations. Contract generated from the documentation by API Evangelist (2026-10-30); not the provider''s own document.'
  name: squaredup-com API
  slug: squaredup-com-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/squaredup-com/mcp/squaredup-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/squaredup-com-hosted-mcp.yml
- group: auth
  href: https://artifacts.apis.io/squaredup-com/well-known/squaredup-com-vercel-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/squaredup-com-vercel-security.txt
- group: auth
  href: https://artifacts.apis.io/squaredup-com/well-known/squaredup-com-squaredup-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/squaredup-com-squaredup-security.txt
- group: commercial
  href: https://artifacts.apis.io/squaredup-com/plans/squaredup-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/squaredup-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/squaredup-com/rules/squaredup-com-rules.yml
  title: ''
  type: Spectral
  url: rules/squaredup-com-rules.yml
- group: design
  href: https://artifacts.apis.io/squaredup-com/json-ld/squaredup-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/squaredup-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/squaredup-com/vocabulary/squaredup-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/squaredup-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/squaredup-com/data-model/squaredup-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/squaredup-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/squaredup-com/changelog/squaredup-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/squaredup-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/squaredup-com/authentication/squaredup-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/squaredup-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/squaredup-com/conformance/squaredup-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/squaredup-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/web.proto
  title: ''
  type: Protobuf
  url: grpc/web.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/visio.proto
  title: ''
  type: Protobuf
  url: grpc/visio.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/vada.proto
  title: ''
  type: Protobuf
  url: grpc/vada.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/timeframe.proto
  title: ''
  type: Protobuf
  url: grpc/timeframe.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/task.proto
  title: ''
  type: Protobuf
  url: grpc/task.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/status.proto
  title: ''
  type: Protobuf
  url: grpc/status.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/sql.proto
  title: ''
  type: Protobuf
  url: grpc/sql.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/sla.proto
  title: ''
  type: Protobuf
  url: grpc/sla.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/scope.proto
  title: ''
  type: Protobuf
  url: grpc/scope.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/rule.proto
  title: ''
  type: Protobuf
  url: grpc/rule.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/performance_shared.proto
  title: ''
  type: Protobuf
  url: grpc/performance_shared.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/performance.proto
  title: ''
  type: Protobuf
  url: grpc/performance.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/options.proto
  title: ''
  type: Protobuf
  url: grpc/options.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/monitor.proto
  title: ''
  type: Protobuf
  url: grpc/monitor.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/misc.proto
  title: ''
  type: Protobuf
  url: grpc/misc.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/legacy.proto
  title: ''
  type: Protobuf
  url: grpc/legacy.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/image.proto
  title: ''
  type: Protobuf
  url: grpc/image.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/heuristics.proto
  title: ''
  type: Protobuf
  url: grpc/heuristics.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/dynamic.proto
  title: ''
  type: Protobuf
  url: grpc/dynamic.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/dashboard.proto
  title: ''
  type: Protobuf
  url: grpc/dashboard.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/azure.proto
  title: ''
  type: Protobuf
  url: grpc/azure.proto
- group: other
  href: https://artifacts.apis.io/squaredup-com/grpc/alert.proto
  title: ''
  type: Protobuf
  url: grpc/alert.proto
- group: agent
  href: https://artifacts.apis.io/squaredup-com/llms/squaredup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/squaredup-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/squaredup-com/well-known/squaredup-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/squaredup-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/squaredup-com/hosts/squaredup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/squaredup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/squaredup-com/vendors/squaredup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/squaredup-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/squaredup-com/packages/squaredup-com-packages.yml
  title: ''
  type: SDKs
  url: packages/squaredup-com-packages.yml
- group: build
  href: https://artifacts.apis.io/squaredup-com/packages/squaredup-com-packages.yml
  title: ''
  type: Packages
  url: packages/squaredup-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://squaredup.statuspage.io
- group: auth
  href: https://artifacts.apis.io/squaredup-com/security/squaredup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squaredup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://squaredup.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://squaredup.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.squaredup.com/
- group: docs
  title: ''
  type: APIReference
  url: https://squaredup.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://squaredup.com/product/
- group: operate
  title: ''
  type: Support
  url: https://squaredup.com/support/
- group: company
  title: ''
  type: Blog
  url: https://squaredup.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/squaredup
- group: operate
  title: ''
  type: Roadmap
  url: https://squaredup.com/roadmap/
- group: commercial
  title: ''
  type: Pricing
  url: https://squaredup.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://squaredup.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://squaredup.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://squaredup.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/squaredup-com/terms/squaredup-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/squaredup-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/squaredup-com/privacy/squaredup-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/squaredup-com-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/squaredup-com/ai-preferences/squaredup-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/squaredup-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/squaredup-com/data-license/squaredup-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/squaredup-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/squaredup/mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/squaredup/plugins
created: '2026-10-30'
description: SquaredUp provides a total observability platform delivering unified dashboards, monitoring and analytics across 100+ tools without data migration. It helps modern enterprises build, run, and optimize complex digital services by surfacing data for faster, better decisions. Features include AI‑driven SmartViz assistant, extensive plugins, API & automation capabilities, and a SaaS offering for IT, DevOps, SRE, MSPs and platform engineering teams.
finops:
- has_sources: true
  method: derived
  name: squaredup-com Finops
  primary_unit: ''
  service_category: ''
  slug: squaredup-com-finops
  template: true
image: https://cdn.sanity.io/images/z7wg6mcy/production-2025/980cd69f4384ee1351c7f7697441df40bac9943f-389x415.png
json_schemas:
- name: PostV1BillingBuyRequest
  property_count: 2
  slug: squaredup-com-post-v1-billing-buy-request
- name: PostV1BillingBuyResponse
  property_count: 3
  slug: squaredup-com-post-v1-billing-buy-response
- name: PostV1RegistrarDomainsPriceRequest
  property_count: 1
  slug: squaredup-com-post-v1-registrar-domains-price-request
- name: PostV1RegistrarDomainsSearchRequest
  property_count: 1
  slug: squaredup-com-post-v1-registrar-domains-search-request
jsonld:
- class_count: 4
  name: Squaredup Com Context
  property_count: 6
  slug: squaredup-com-context
layout: provider
modified: '2026-10-30'
name: squaredup-com
nav: Providers
network: true
overview: 'squaredup-com is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Observability, Dashboards, Monitoring, IT Operations, and Software-as-a-Service.


  The squaredup-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  squaredup-com''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 53 more developer resources.'
plans:
- name: squaredup-com Plans Pricing
  plan_count: 4
  slug: squaredup-com-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: squaredup-com Rate Limits
  slug: squaredup-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: squaredup-com API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: squaredup-com-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 35.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.59
  coverage:
    artifact_dirs: 40
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 34.2
    discoverability: 76.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/squaredup-com/squaredup-com-2026-11-03T143701.png
security:
- kind: authentication
  name: squaredup-com Authentication
  slug: squaredup-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: squaredup-com Domain Security
  slug: squaredup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: squaredup-com
tags:
- Observability
- Dashboards
- Monitoring
- IT Operations
- Software-as-a-Service
- B2B
website: https://squaredup.com/
---
