---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Documentation for Revup promotion marketing guides and API reference (no public machine‑readable spec found).
  name: Revup Guides API
  slug: revup-guides-api
- description: 'Revup API as documented publicly: 21 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Revup API
  slug: revup-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Revup Com Webhooks
  slug: revup-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/revup-com/plans/revup-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revup-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/revup-com/rules/revup-com-rules.yml
  title: ''
  type: Spectral
  url: rules/revup-com-rules.yml
- group: design
  href: https://artifacts.apis.io/revup-com/json-ld/revup-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/revup-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/revup-com/vocabulary/revup-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/revup-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/revup-com/asyncapi/revup-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/revup-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/revup-com/data-model/revup-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revup-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/revup-com/authentication/revup-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revup-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/revup-com/conformance/revup-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revup-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/revup-com/llms/revup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revup-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/revup-com/well-known/revup-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revup-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/revup-com/hosts/revup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/revup-com/vendors/revup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revup-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revup.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://help.revup.com
- group: auth
  title: ''
  type: Security
  url: https://revup.com/security/
- group: start
  title: ''
  type: Login
  url: https://revup.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://revup.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://revup.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.revup.com/en/articles/1860987-integrations-overview-and-shared-setup-concepts
- group: docs
  title: ''
  type: Documentation
  url: https://help.revup.com/
- group: auth
  href: https://artifacts.apis.io/revup-com/security/revup-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/revup-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/revup-com/security/revup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revup.com/
- group: company
  title: ''
  type: About
  url: https://revup.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://revup.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revup.com/privacy
coverage:
  checked: '2026-11-23'
  detail: Guides page provides HTML documentation but no OpenAPI/AsyncAPI/GraphQL spec is available.
  evidence:
  - status: 200
    url: https://revup.com/guides/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Revup provides promotion marketing and customer intelligence software for consumer brands and agencies. Its platform enables creation of sweepstakes, contests, giveaways, instant wins, forms, quizzes, surveys and purchase sweepstakes, turning engagement into unified customer intelligence. Revup offers key facts, product details, pricing, support, and FAQs on its site.
image: https://revup.com/assets/marketing/images/revup-og.png
json_schemas:
- name: GetApiV1PromotionsPromotionidParticipantsParticipantidRespon
  property_count: 6
  slug: revup-com-get-api-v1-promotions-promotionid-participants-participantid-respon
- name: GetApiV1PromotionsPromotionidWinnersResponse
  property_count: 4
  slug: revup-com-get-api-v1-promotions-promotionid-winners-response
- name: GetPromotionsPromotionidParticipantsResponse
  property_count: 15
  slug: revup-com-get-promotions-promotionid-participants-response
- name: GetPromotionsPromotionidResponse
  property_count: 11
  slug: revup-com-get-promotions-promotionid-response
- name: GetPromotionsPromotionidWinnersResponse
  property_count: 17
  slug: revup-com-get-promotions-promotionid-winners-response
- name: GetPromotionsResponse
  property_count: 11
  slug: revup-com-get-promotions-response
jsonld:
- class_count: 19
  name: Revup Com Context
  property_count: 54
  slug: revup-com-context
layout: provider
modified: '2026-11-23'
name: Revup
nav: Providers
network: true
overview: 'Revup is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Promotion, Marketing, Sweepstakes, Customer Intelligence, and Software.


  The Revup catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Revup''s developer surface includes authentication, support, changelog, engineering blog, getting-started guide, documentation, pricing, and 19 more developer resources.'
plans:
- name: Revup Plans Pricing
  plan_count: 5
  slug: revup-com-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Revup API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: revup-com-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 43.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.95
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
    contract_quality: 35.7
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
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
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Revup Authentication
  slug: revup-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Revup Domain Security
  slug: revup-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Revup Trust Center
  slug: revup-com-trust-center
  summary_line: trust center published
slug: revup-com
tags:
- Promotion
- Marketing
- Sweepstakes
- Customer Intelligence
- Software
website: https://revup.com/
---
