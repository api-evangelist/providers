---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Spark Ads API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Spark Ads API
  slug: sparkads-dev-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/sparkads-dev/capabilities/sparkads-dev-capability-edges.yml
  title: Spark Ads Business Capability Map
  type: CapabilityMap
  url: capabilities/sparkads-dev-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/sparkads-dev/rules/sparkads-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/sparkads-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/sparkads-dev/json-ld/sparkads-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sparkads-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/sparkads-dev/vocabulary/sparkads-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sparkads-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sparkads-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sparkads-dev/data-model/sparkads-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sparkads-dev-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://sparkads.dev/terms
- group: design
  href: https://artifacts.apis.io/sparkads-dev/conformance/sparkads-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sparkads-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sparkads-dev/llms/sparkads-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sparkads-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/sparkads-dev/well-known/sparkads-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sparkads-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/sparkads-dev/well-known/sparkads-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sparkads-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/sparkads-dev/hosts/sparkads-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sparkads-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sparkads-dev/vendors/sparkads-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sparkads-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sparkads-dev/security/sparkads-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sparkads-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sparkads-dev/security/sparkads-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sparkads-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sparkads.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://sparkads.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sparkads.dev/docs/api
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sparkads.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sparkads.dev/terms
- group: operate
  title: ''
  type: Contact
  url: https://sparkads.dev/contact
coverage:
  checked: '2026-11-25'
  detail: Docs are served as HTML with embedded scripts and no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://sparkads.dev/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: Spark Ads is a platform that sells advertising slots by the hour across a network of dashboards. Advertisers can purchase a one‑hour slot for $9 per month, targeting specific time zones and audiences. The service includes a dashboard, API for managing slots, and integrates with SparkPay for payments. Spark Games Ltd, registered in England and Wales, operates the service and handles data protection as outlined in its privacy policy.
image: https://sparkads.dev/opengraph-image?160b21b2dd33e4fa
json_schemas:
- name: GetApiServeResponse
  property_count: 24
  slug: sparkads-dev-get-api-serve-response
- name: PostApiTallyRequest
  property_count: 5
  slug: sparkads-dev-post-api-tally-request
- name: PostApiTallyResponse
  property_count: 3
  slug: sparkads-dev-post-api-tally-response
jsonld:
- class_count: 3
  name: Sparkads Dev Context
  property_count: 15
  slug: sparkads-dev-context
layout: provider
modified: '2026-11-25'
name: Spark Ads
nav: Providers
network: true
overview: 'Spark Ads is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Platform, Dashboards, and Payments.


  The Spark Ads catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Spark Ads'' developer surface includes documentation, API reference, and 19 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Spark Ads API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: sparkads-dev-rules
score:
  band: thin
  composite: 26.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.4
      facet: regulatory
      mean: 19.5
      score: 22.2
      weight: 0.15
    base: 26.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.54
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 24.4
    developer_ergonomics: 22.6
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.5
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spark Ads Domain Security
  slug: sparkads-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Spark Ads Vulnerability Disclosure
  slug: sparkads-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sparkads-dev
tags:
- Advertising
- Platform
- Dashboards
- Payments
website: https://sparkads.dev/
---
