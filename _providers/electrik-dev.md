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
    event_surface_described: verified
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
  score: 21.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Electrik API provides endpoints for managing SaaS features such as authentication, teams, billing, and configuration.
  name: Electrik API
  slug: electrik-api
- description: 'Electrik API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-06); not the provider''s own document.'
  name: Electrik API
  slug: electrik-dev-api
artifact_total: 10
asyncapis:
- description: ''
  name: Electrik Dev Webhooks
  slug: electrik-dev-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/electrik-dev/plans/electrik-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/electrik-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/electrik-dev/rules/electrik-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/electrik-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/electrik-dev/json-ld/electrik-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/electrik-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/electrik-dev/vocabulary/electrik-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/electrik-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/electrik-dev/asyncapi/electrik-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/electrik-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/electrik-dev/data-model/electrik-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/electrik-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/electrik-dev/changelog/electrik-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/electrik-dev-changelog.yml
- group: auth
  href: https://artifacts.apis.io/electrik-dev/authentication/electrik-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/electrik-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/electrik-dev/conformance/electrik-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/electrik-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/electrik-dev/llms/electrik-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/electrik-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/electrik-dev/well-known/electrik-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/electrik-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/electrik-dev/hosts/electrik-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/electrik-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/electrik-dev/vendors/electrik-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/electrik-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://electrik.dev/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://electrik.dev/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://electrik.dev/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://electrik.dev/docs/reference/roadmap
- group: start
  title: ''
  type: GettingStarted
  url: https://electrik.dev/docs/getting-started/introduction
- group: docs
  title: ''
  type: Documentation
  url: https://docs.electrik.dev/
- group: auth
  href: https://artifacts.apis.io/electrik-dev/security/electrik-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/electrik-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://electrik.dev/
coverage:
  checked: '2026-11-06'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://electrik.dev/docs/reference/roadmap
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-06'
description: Electrik provides a Laravel SaaS starter package that includes authentication, team workspaces, Stripe billing integration, and a Slate UI. It ships as a Composer package with full source features, a $0 grant for open‑source use, and commercial licensing from $99. The platform enables rapid SaaS development with built‑in multi‑tenant support and extensible components.
image: https://electrik.dev/images/og-default.png
json_schemas:
- name: Get1XGettingStartedInstallationMdResponse
  property_count: 1
  slug: electrik-dev-get1-xgetting-started-installation-md-response
- name: PostApiElectrikUsageRequest
  property_count: 2
  slug: electrik-dev-post-api-electrik-usage-request
jsonld:
- class_count: 2
  name: Electrik Dev Context
  property_count: 3
  slug: electrik-dev-context
layout: provider
modified: '2026-11-06'
name: Electrik
nav: Providers
network: true
overview: 'Electrik is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Laravel, Software-as-a-Service, Stripe, and Open Source.


  The Electrik catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Electrik''s developer surface includes changelog, authentication, pricing, API reference, getting-started guide, documentation, and 15 more developer resources.'
plans:
- name: Electrik Plans Pricing
  plan_count: 2
  slug: electrik-dev-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Electrik API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: electrik-dev-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 35.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.91
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.4
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Electrik Authentication
  slug: electrik-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Electrik Domain Security
  slug: electrik-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: electrik-dev
tags:
- Company
- Laravel
- Software-as-a-Service
- Stripe
- Open Source
- PHP
website: https://electrik.dev/
---
