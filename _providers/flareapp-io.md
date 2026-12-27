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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Flare API for managing projects, errors, and performance monitoring.
  name: Flare API
  slug: flare-api
- baseURL: https://flareapp.io/api
  baseurl_source: declared
  description: Using our easy-to-use REST API you can administer projects, errors, and performance monitoring data.
  name: Flare API API
  slug: flare-api-api
artifact_total: 13
asyncapis:
- description: ''
  name: Flareapp Io Webhooks
  slug: flareapp-io-webhooks
common:
- group: design
  href: https://artifacts.apis.io/flareapp-io/rules/flareapp-io-rules.yml
  title: ''
  type: Spectral
  url: rules/flareapp-io-rules.yml
- group: design
  href: https://artifacts.apis.io/flareapp-io/json-ld/flareapp-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/flareapp-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/flareapp-io/vocabulary/flareapp-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flareapp-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/flareapp-io/asyncapi/flareapp-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/flareapp-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/flareapp-io/conformance/flareapp-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flareapp-io-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/flareapp-io/plans/flareapp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flareapp-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/flareapp-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/flareapp-io/data-model/flareapp-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/flareapp-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/flareapp-io/cli/flareapp-io-cli.yml
  title: ''
  type: CLI
  url: cli/flareapp-io-cli.yml
- group: design
  href: https://artifacts.apis.io/flareapp-io/errors/flareapp-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flareapp-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/flareapp-io/well-known/flareapp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flareapp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/flareapp-io/hosts/flareapp-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flareapp-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/flareapp-io/vendors/flareapp-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flareapp-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/flareapp-io/packages/flareapp-io-packages.yml
  title: ''
  type: SDKs
  url: packages/flareapp-io-packages.yml
- group: build
  href: https://artifacts.apis.io/flareapp-io/packages/flareapp-io-packages.yml
  title: ''
  type: Packages
  url: packages/flareapp-io-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.flareapp.io/
- group: start
  title: ''
  type: Login
  url: https://flareapp.io/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://flareapp.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://flareapp.io/docs/flare/general/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://flareapp.io/docs/flare/general/using-the-api
- group: auth
  href: https://artifacts.apis.io/flareapp-io/security/flareapp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flareapp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flareapp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://flareapp.io/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://flareapp.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://flareapp.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flareapp.io/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flareapp.io/privacy-cookie-policy
- group: operate
  title: ''
  type: Support
  url: https://flareapp.io/support
- group: operate
  title: ''
  type: Roadmap
  url: https://flareapp.io/roadmap
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://flareapp.io/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://flareapp.io/mcp
  - status: 200
    url: https://flareapp.io/
  reason: partner-login
  state: gated
created: '2026-11-08'
description: Flare, built by Spatie in Belgium, provides full‑stack error tracking, performance monitoring, logging and AI‑assisted debugging for Laravel, PHP and JavaScript applications. It offers a free trial, integrates with GitHub, GitLab, Jira and many other tools, and emphasizes GDPR‑compliant data handling. The platform aims to simplify monitoring and accelerate issue resolution for developers.
image: https://assets.flareapp.io/production/images/front/og/default.jpg
json_schemas:
- name: baseProject
  property_count: 12
  slug: flareapp-io-base-project
- name: errorOccurrence
  property_count: 25
  slug: flareapp-io-error-occurrence
- name: monitoringAggregation
  property_count: 5
  slug: flareapp-io-monitoring-aggregation
- name: monitoringMetrics
  property_count: 8
  slug: flareapp-io-monitoring-metrics
- name: monitoringTrend
  property_count: 14
  slug: flareapp-io-monitoring-trend
- name: paginatedResult
  property_count: 3
  slug: flareapp-io-paginated-result
jsonld:
- class_count: 37
  name: Flareapp Io Context
  property_count: 156
  slug: flareapp-io-context
layout: provider
modified: '2026-11-08'
name: Flare
nav: Providers
network: true
overview: 'Flare publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Monitoring, Error Tracking, Performance, and Logging.


  The Flare catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Flare''s developer surface includes CLI, changelog, getting-started guide, API reference, documentation, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Flare Plans Pricing
  plan_count: 4
  slug: flareapp-io-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Flare API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 4
    warn: 5
  slug: flareapp-io-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.97
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 52.9
    discoverability: 76.8
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.0
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Flare Domain Security
  slug: flareapp-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: flareapp-io
tags:
- Company
- Monitoring
- Error Tracking
- Performance
- Logging
- Artificial Intelligence
website: https://flareapp.io/
---
