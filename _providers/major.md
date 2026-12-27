---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    operation_distinctiveness: false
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Major platform
  name: Major API
  slug: major-api-2
- baseURL: https://install.major.build
  baseurl_source: declared
  description: Major API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Major API
  slug: major-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/major/plans/major-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/major-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/major/rules/major-rules.yml
  title: ''
  type: Spectral
  url: rules/major-rules.yml
- group: design
  href: https://artifacts.apis.io/major/json-ld/major-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/major-context.jsonld
- group: design
  href: https://artifacts.apis.io/major/vocabulary/major-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/major-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/major/data-model/major-data-model.yml
  title: ''
  type: DataModel
  url: data-model/major-data-model.yml
- group: build
  href: https://artifacts.apis.io/major/cli/major-cli.yml
  title: ''
  type: CLI
  url: cli/major-cli.yml
- group: operate
  href: https://artifacts.apis.io/major/lifecycle/major-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/major-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/major/lifecycle/major-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/major-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/major/conformance/major-conformance.yml
  title: ''
  type: Conformance
  url: conformance/major-conformance.yml
- group: agent
  href: https://artifacts.apis.io/major/llms/major-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/major-llms.txt
- group: other
  href: https://artifacts.apis.io/major/a2a/major-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/major-a2a.yml
- group: agent
  href: https://artifacts.apis.io/major/well-known/major-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/major-well-known.yml
- group: other
  href: https://artifacts.apis.io/major/hosts/major-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/major-hosts.yml
- group: other
  href: https://artifacts.apis.io/major/vendors/major-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/major-vendors.yml
- group: build
  href: https://artifacts.apis.io/major/packages/major-packages.yml
  title: ''
  type: SDKs
  url: packages/major-packages.yml
- group: build
  href: https://artifacts.apis.io/major/packages/major-packages.yml
  title: ''
  type: Packages
  url: packages/major-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.major.build/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://app.major.build/create-account
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.major.build/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.major.build/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/major-technology
- group: company
  title: ''
  type: Blog
  url: https://www.major.build/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.major.build/get-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.major.build/
- group: auth
  href: https://artifacts.apis.io/major/security/major-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/major-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://major.build
coverage:
  checked: '2026-12-23'
  detail: Documentation is publicly available at https://docs.major.build but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.major.build
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Major provides infrastructure for enterprise AI, enabling teams to deploy, audit, and collaborate on AI-driven applications and workflows. The platform offers tools for building, managing, and scaling AI solutions across organizations, focusing on security, compliance, and ease of integration.
image: https://www.major.build/og.png
json_schemas:
- name: GetApiResourceDoctypeDoctypeResponse
  property_count: 1
  slug: major-get-api-resource-doctype-doctype-response
- name: PostApiMethodFrappeClientCancelRequest
  property_count: 2
  slug: major-post-api-method-frappe-client-cancel-request
- name: PostApiMethodFrappeClientCancelResponse
  property_count: 1
  slug: major-post-api-method-frappe-client-cancel-response
- name: PostApplicationsRequest
  property_count: 3
  slug: major-post-applications-request
- name: PostWebhookTriggersWebhookidEventsRequest
  property_count: 1
  slug: major-post-webhook-triggers-webhookid-events-request
- name: PostWebhookTriggersWebhookidEventsResponse
  property_count: 4
  slug: major-post-webhook-triggers-webhookid-events-response
jsonld:
- class_count: 10
  name: Major Context
  property_count: 10
  slug: major-context
layout: provider
modified: '2026-12-21'
name: Major
nav: Providers
network: true
overview: 'Major is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  The Major catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Major''s developer surface includes CLI, signup flow, pricing, engineering blog, getting-started guide, documentation, and 20 more developer resources.'
plans:
- name: Major Plans Pricing
  plan_count: 2
  slug: major-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Major API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 1
  slug: major-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 35.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.37
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 11.9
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Major Domain Security
  slug: major-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: major
tags:
- Company
website: https://major.build
---
