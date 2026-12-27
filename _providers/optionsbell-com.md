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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: mostly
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'OptionsBell API as documented publicly: 30 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OptionsBell API
  slug: optionsbell-com-api
artifact_total: 9
asyncapis:
- description: ''
  name: Optionsbell Com Webhooks
  slug: optionsbell-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/optionsbell-com/capabilities/optionsbell-com-capability-edges.yml
  title: OptionsBell Business Capability Map
  type: CapabilityMap
  url: capabilities/optionsbell-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/optionsbell-com/rules/optionsbell-com-rules.yml
  title: ''
  type: Spectral
  url: rules/optionsbell-com-rules.yml
- group: design
  href: https://artifacts.apis.io/optionsbell-com/json-ld/optionsbell-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/optionsbell-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/optionsbell-com/vocabulary/optionsbell-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/optionsbell-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/optionsbell-com/asyncapi/optionsbell-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/optionsbell-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/optionsbell-com/data-model/optionsbell-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/optionsbell-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/optionsbell-com/conformance/optionsbell-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/optionsbell-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/optionsbell-com/llms/optionsbell-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optionsbell-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/optionsbell-com/well-known/optionsbell-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/optionsbell-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/optionsbell-com/hosts/optionsbell-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/optionsbell-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/optionsbell-com/vendors/optionsbell-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/optionsbell-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://optionsbell.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://optionsbell.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://optionsbell.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://optionsbell.com/docs
- group: auth
  href: https://artifacts.apis.io/optionsbell-com/security/optionsbell-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optionsbell-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://optionsbell.com/
created: '2026-11-20'
description: OptionsBell provides real‑time alerts for unusual options activity, gamma exposure, and institutional flow on US‑listed stocks. Users receive email notifications scanned every five minutes, with customizable filters for volume, open interest, premium, implied volatility, and days‑to‑expiry. The service supports up to ten custom alerts on 150 tickers each, helping traders spot market moves early.
image: https://optionsbell.com/opengraph-image?dd4a0ad1f483bcdd
json_schemas:
- name: PatchApiV1WebhooksIdRequest
  property_count: 6
  slug: optionsbell-com-patch-api-v1-webhooks-id-request
- name: PostApiV1WebhooksRequest
  property_count: 6
  slug: optionsbell-com-post-api-v1-webhooks-request
- name: PostApiV1WebhooksResponse
  property_count: 15
  slug: optionsbell-com-post-api-v1-webhooks-response
- name: PutApiV1AlertsIdWebhookRequest
  property_count: 1
  slug: optionsbell-com-put-api-v1-alerts-id-webhook-request
jsonld:
- class_count: 4
  name: Optionsbell Com Context
  property_count: 15
  slug: optionsbell-com-context
layout: provider
modified: '2026-11-20'
name: OptionsBell
nav: Providers
network: true
overview: 'OptionsBell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Alerts, Options, and Stocks.


  The OptionsBell catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OptionsBell''s developer surface includes engineering blog, API reference, and 15 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: OptionsBell API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: optionsbell-com-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 25.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.67
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 30.7
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OptionsBell Domain Security
  slug: optionsbell-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: optionsbell-com
tags:
- Company
- Finance
- Alerts
- Options
- Stocks
website: https://optionsbell.com/
---
