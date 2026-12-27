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
  dimensions:
    agent_card: false
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Seovyn API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-24); not the provider''s own document.'
  name: Seovyn API
  slug: seovyn-com-api
artifact_total: 9
asyncapis:
- description: ''
  name: Seovyn Com Webhooks
  slug: seovyn-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/seovyn-com/plans/seovyn-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seovyn-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seovyn-com/rules/seovyn-com-rules.yml
  title: ''
  type: Spectral
  url: rules/seovyn-com-rules.yml
- group: design
  href: https://artifacts.apis.io/seovyn-com/json-ld/seovyn-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/seovyn-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/seovyn-com/vocabulary/seovyn-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/seovyn-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/seovyn-com/asyncapi/seovyn-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/seovyn-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/seovyn-com/data-model/seovyn-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/seovyn-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/seovyn-com/security/seovyn-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/seovyn-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/seovyn-com/conformance/seovyn-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seovyn-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seovyn-com/llms/seovyn-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seovyn-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/seovyn-com/well-known/seovyn-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/seovyn-com-security.txt
- group: agent
  href: https://artifacts.apis.io/seovyn-com/well-known/seovyn-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seovyn-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/seovyn-com/hosts/seovyn-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seovyn-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/seovyn-com/vendors/seovyn-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seovyn-com-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://seovyn.com/integrations/webhook
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seovyn.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seovyn.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://seovyn.com/docs/plans-and-usage
- group: start
  title: ''
  type: Login
  url: https://app.seovyn.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://seovyn.com/docs
- group: company
  title: ''
  type: Blog
  url: https://seovyn.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://seovyn.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/seovyn-com/security/seovyn-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/seovyn-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/seovyn-com/security/seovyn-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seovyn-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seovyn.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.seovyn.com/mcp
  - status: 200
    url: https://seovyn.com/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: Seovyn provides an autonomous SEO content agent that researches keywords, writes articles from real sources, and publishes them to platforms like WordPress, Shopify, Webflow, and more. Users approve initial drafts, after which the system can autopilot approved content, tracking performance in Google Search Console. The service offers free and paid plans, with tiered article limits and pricing.
image: https://seovyn.com/opengraph-image?5a5005b3965af5c8
json_schemas:
- name: PostApiContentWebhookRequest
  property_count: 24
  slug: seovyn-com-post-api-content-webhook-request
- name: PostApiContentWebhookResponse
  property_count: 2
  slug: seovyn-com-post-api-content-webhook-response
jsonld:
- class_count: 2
  name: Seovyn Com Context
  property_count: 24
  slug: seovyn-com-context
layout: provider
modified: '2026-11-24'
name: Seovyn
nav: Providers
network: true
overview: 'Seovyn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Content Automation, Artificial Intelligence, Marketing, and Software-as-a-Service.


  The Seovyn catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Seovyn''s developer surface includes pricing, documentation, engineering blog, getting-started guide, and 20 more developer resources.'
plans:
- name: Seovyn Plans Pricing
  plan_count: 3
  slug: seovyn-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: Seovyn API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: seovyn-com-rules
score:
  band: thin
  composite: 38.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 36.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.82
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 29.2
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Seovyn Domain Security
  slug: seovyn-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Seovyn Vulnerability Disclosure
  slug: seovyn-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: seovyn-com
tags:
- SEO
- Content Automation
- Artificial Intelligence
- Marketing
- Software-as-a-Service
- Company
website: https://seovyn.com/
---
