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
    error_semantics: derived
    event_surface_described: false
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Align AI platform providing meeting automation.
  name: Align API
  slug: align-api
- description: 'HUDL API API: 684 operations.'
  name: HUDL API API
  slug: hudl-api-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/meet-align-com/plans/meet-align-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meet-align-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meet-align-com/rules/meet-align-com-rules.yml
  title: ''
  type: Spectral
  url: rules/meet-align-com-rules.yml
- group: design
  href: https://artifacts.apis.io/meet-align-com/json-ld/meet-align-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/meet-align-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/meet-align-com/vocabulary/meet-align-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meet-align-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/meet-align-com/data-model/meet-align-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/meet-align-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/meet-align-com/errors/meet-align-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/meet-align-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/meet-align-com/conformance/meet-align-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meet-align-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/meet-align-com/llms/meet-align-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meet-align-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/meet-align-com/well-known/meet-align-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meet-align-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/meet-align-com/hosts/meet-align-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meet-align-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/meet-align-com/vendors/meet-align-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meet-align-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://meet-align.com/security
- group: start
  title: ''
  type: Login
  url: https://auth.meet-align.com/signin
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.meet-align.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.meet-align.com/guide/getting-started
- group: auth
  href: https://artifacts.apis.io/meet-align-com/security/meet-align-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/meet-align-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/meet-align-com/security/meet-align-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meet-align-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meet-align.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.meet-align.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.meet-align.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://meet-align.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meet-align.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meet-align.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://meet-align.com/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.meet-align.com
created: '2026-11-18'
description: Align AI (meet-align.com) provides an AI‑powered platform that transforms meeting stand‑ups into actionable Jira and Linear tickets. It captures spoken decisions from video calls on Meet, Teams, Zoom, and Slack, then syncs tasks bidirectionally with development tools. The service offers extensions, a notetaker, and integrations for automated ticket creation, supporting free trials and enterprise plans. Align AI aims to streamline workflow automation, reduce manual entry, and keep teams aligned across communication channels.
image: https://meet-align.com/opengraph-image?e753eebb994fe6d1
json_schemas:
- name: AgreementBody
  property_count: 15
  slug: meet-align-com-agreement-body
- name: CheckoutBody
  property_count: 5
  slug: meet-align-com-checkout-body
- name: CouponBody
  property_count: 11
  slug: meet-align-com-coupon-body
- name: QuoteBody
  property_count: 4
  slug: meet-align-com-hudl-api-routers-billing-checkout-quote-body
- name: ManualBody
  property_count: 4
  slug: meet-align-com-manual-body
- name: PaymentBody
  property_count: 12
  slug: meet-align-com-payment-body
jsonld:
- class_count: 41
  name: Meet Align Com Context
  property_count: 87
  slug: meet-align-com-context
layout: provider
modified: '2026-11-18'
name: Align AI
nav: Providers
network: true
overview: 'Align AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including HUDL API API, and 1 more. Tagged areas include Artificial Intelligence, Automation, Meetings, Jira, and Linear.


  The Align AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Align AI''s developer surface includes changelog, getting-started guide, documentation, API reference, pricing, engineering blog, and 19 more developer resources.'
plans:
- name: Align AI Plans Pricing
  plan_count: 4
  slug: meet-align-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: Align AI API Rules
  rule_count: 34
  severity_counts:
    error: 25
    hint: 0
    info: 2
    warn: 7
  slug: meet-align-com-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 48.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.47
  coverage:
    artifact_dirs: 21
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/meet-align-com/meet-align-com-2026-12-08T230623.png
security:
- kind: domain-security
  name: Align AI Domain Security
  slug: meet-align-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Align AI Trust Center
  slug: meet-align-com-trust-center
  summary_line: trust center published
slug: meet-align-com
tags:
- Artificial Intelligence
- Automation
- Meetings
- Jira
- Linear
website: https://meet-align.com/
---
