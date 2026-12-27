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
    auth_clarity: false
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
- description: Snapforge Lab provides a developer API documented in their guides, but no machine‑readable contract was found.
  name: Snapforge Lab API
  slug: snapforge-lab-api
- description: 'Snapforge Lab API as documented publicly: 17 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Snapforge Lab API
  slug: snapforgelab-com-api
artifact_total: 12
asyncapis:
- description: ''
  name: Snapforgelab Com Webhooks
  slug: snapforgelab-com-webhooks
common:
- group: operate
  title: ''
  type: Support
  url: https://snapforgelab.com/support/
- group: commercial
  href: https://artifacts.apis.io/snapforgelab-com/plans/snapforgelab-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snapforgelab-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snapforgelab-com/rules/snapforgelab-com-rules.yml
  title: ''
  type: Spectral
  url: rules/snapforgelab-com-rules.yml
- group: design
  href: https://artifacts.apis.io/snapforgelab-com/json-ld/snapforgelab-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snapforgelab-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/snapforgelab-com/vocabulary/snapforgelab-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snapforgelab-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/snapforgelab-com/asyncapi/snapforgelab-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/snapforgelab-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/snapforgelab-com/data-model/snapforgelab-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snapforgelab-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/snapforgelab-com/conformance/snapforgelab-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snapforgelab-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snapforgelab-com/llms/snapforgelab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snapforgelab-com-llms.txt
- group: other
  href: https://artifacts.apis.io/snapforgelab-com/hosts/snapforgelab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snapforgelab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/snapforgelab-com/vendors/snapforgelab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snapforgelab-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snapforgelab.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snapforgelab.com/privacy/
- group: auth
  href: https://artifacts.apis.io/snapforgelab-com/security/snapforgelab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapforgelab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snapforgelab.com/
- group: docs
  title: ''
  type: Documentation
  url: https://snapforgelab.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://snapforgelab.com/free-audit
- group: commercial
  title: ''
  type: Pricing
  url: https://snapforgelab.com/launch-fix-sprint/
coverage:
  checked: '2026-11-25'
  detail: Guides are public HTML but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be located despite exhaustive discovery.
  evidence:
  - status: 200
    url: https://snapforgelab.com/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: Snapforge Lab provides independent security audits and fixes for AI‑built applications such as Replit, Lovable, Bolt and Supabase. It offers a free read‑only audit, paid launch‑fix sprints, ongoing monitoring, and custom business‑app development, helping developers secure data, secrets, CORS and webhooks.
image: https://snapforgelab.com/og.png?v=3
json_schemas:
- name: GetApiDoesNotExistResponse
  property_count: 2
  slug: snapforgelab-com-get-api-does-not-exist-response
- name: GetRobotsTxtResponse
  property_count: 1
  slug: snapforgelab-com-get-robots-txt-response
- name: PostApiCronDailyDigestResponse
  property_count: 1
  slug: snapforgelab-com-post-api-cron-daily-digest-response
- name: PostApiStripeWebhookRequest
  property_count: 2
  slug: snapforgelab-com-post-api-stripe-webhook-request
- name: PostApiStripeWebhookResponse
  property_count: 2
  slug: snapforgelab-com-post-api-stripe-webhook-response
jsonld:
- class_count: 5
  name: Snapforgelab Com Context
  property_count: 6
  slug: snapforgelab-com-context
layout: provider
modified: '2026-11-24'
name: Snapforge Lab
nav: Providers
network: true
overview: 'Snapforge Lab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Audit, Artificial Intelligence, Replit, and Web Development.


  The Snapforge Lab catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Snapforge Lab''s developer surface includes support, documentation, getting-started guide, pricing, and 14 more developer resources.'
plans:
- name: Snapforge Lab Plans Pricing
  plan_count: 3
  slug: snapforgelab-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: Snapforge Lab API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: snapforgelab-com-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.64
  coverage:
    artifact_dirs: 17
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.6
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Snapforge Lab Domain Security
  slug: snapforgelab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: snapforgelab-com
tags:
- Security
- Audit
- Artificial Intelligence
- Replit
- Web Development
website: https://snapforgelab.com/
---
