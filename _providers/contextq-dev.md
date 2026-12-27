---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Persistent, searchable memory API for AI coding agents. Documentation at https://app.contextq.dev/docs
  name: ContextQ API
  slug: contextq-api
- description: 'ContextQ API as documented publicly: 97 operations. Contract generated from the documentation by API Evangelist (2026-11-04); not the provider''s own document.'
  name: ContextQ API
  slug: contextq-dev-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/contextq-dev/capabilities/contextq-dev-capability-edges.yml
  title: ContextQ Business Capability Map
  type: CapabilityMap
  url: capabilities/contextq-dev-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/contextq-dev/plans/contextq-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/contextq-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/contextq-dev/rules/contextq-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/contextq-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/contextq-dev/json-ld/contextq-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/contextq-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/contextq-dev/vocabulary/contextq-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/contextq-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/contextq-dev/data-model/contextq-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/contextq-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/contextq-dev/changelog/contextq-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/contextq-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/contextq-dev/conventions/contextq-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/contextq-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/contextq-dev/conventions/contextq-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/contextq-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/contextq-dev/authentication/contextq-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/contextq-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/contextq-dev/conformance/contextq-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/contextq-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/contextq-dev/llms/contextq-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/contextq-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/contextq-dev/well-known/contextq-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/contextq-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/contextq-dev/hosts/contextq-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/contextq-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/contextq-dev/vendors/contextq-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/contextq-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://contextq.dev/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://contextq.dev/changelog
- group: auth
  href: https://artifacts.apis.io/contextq-dev/security/contextq-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/contextq-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/contextq-dev/security/contextq-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/contextq-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://contextq.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://contextq.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://contextq.dev/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://contextq.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://contextq.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://contextq.dev/privacy
coverage:
  checked: '2026-11-04'
  detail: API documentation is served via Swagger UI HTML pages without a machine‑readable OpenAPI spec
  evidence:
  - status: 200
    url: https://app.contextq.dev/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-04'
description: ContextQ provides persistent, searchable memory for AI coding agents, enabling them to retain and retrieve contextual information across conversations, projects, and tools. The platform offers a suite of MCP tools, integrates with popular AI models, and supports self‑hosted deployments, pricing plans, and extensive documentation for developers.
finops:
- has_sources: true
  method: derived
  name: ContextQ Finops
  primary_unit: subscription
  service_category: ''
  slug: contextq-dev-finops
  template: false
image: https://contextq.dev/og.png
json_schemas:
- name: GetPluginInstallShResponse
  property_count: 1
  slug: contextq-dev-get-plugin-install-sh-response
- name: PostApiGoalSyncRequest
  property_count: 2
  slug: contextq-dev-post-api-goal-sync-request
- name: PostApiGoalSyncResponse
  property_count: 3
  slug: contextq-dev-post-api-goal-sync-response
- name: PostApiWebhookEndpointsIdTestResponse
  property_count: 5
  slug: contextq-dev-post-api-webhook-endpoints-id-test-response
jsonld:
- class_count: 4
  name: q Dev Context
  property_count: 3
  slug: contextq-dev-context
layout: provider
modified: '2026-11-04'
name: ContextQ
nav: Providers
network: true
overview: 'ContextQ is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Persistent, Context, and Agents.


  The ContextQ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ContextQ''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, and 20 more developer resources.'
plans:
- name: ContextQ Plans Pricing
  plan_count: 4
  slug: contextq-dev-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: ContextQ API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: contextq-dev-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 37.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.63
  coverage:
    artifact_dirs: 25
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 23.1
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.6
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ContextQ Authentication
  slug: contextq-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ContextQ Domain Security
  slug: contextq-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ContextQ Vulnerability Disclosure
  slug: contextq-dev-vulnerability-disclosure
  summary_line: no policy recorded
slug: contextq-dev
tags:
- Artificial Intelligence
- Memory
- Persistent
- Context
- Agents
- Platform
website: https://contextq.dev/
---
