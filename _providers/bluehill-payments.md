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
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BlueHill Payments API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-13); not the provider's own document.
  name: BlueHill Payments API
  slug: bluehill-payments-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/bluehill-payments/plans/bluehill-payments-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bluehill-payments-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/bluehill-payments/rules/bluehill-payments-rules.yml
  title: ''
  type: Spectral
  url: rules/bluehill-payments-rules.yml
- group: design
  href: https://artifacts.apis.io/bluehill-payments/json-ld/bluehill-payments-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bluehill-payments-context.jsonld
- group: design
  href: https://artifacts.apis.io/bluehill-payments/vocabulary/bluehill-payments-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bluehill-payments-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bluehill-payments/data-model/bluehill-payments-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bluehill-payments-data-model.yml
- group: design
  href: https://artifacts.apis.io/bluehill-payments/conformance/bluehill-payments-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bluehill-payments-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bluehill-payments/llms/bluehill-payments-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bluehill-payments-llms.txt
- group: other
  href: https://artifacts.apis.io/bluehill-payments/a2a/bluehill-payments-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/bluehill-payments-a2a.yml
- group: agent
  href: https://artifacts.apis.io/bluehill-payments/well-known/bluehill-payments-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bluehill-payments-well-known.yml
- group: other
  href: https://artifacts.apis.io/bluehill-payments/hosts/bluehill-payments-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bluehill-payments-hosts.yml
- group: other
  href: https://artifacts.apis.io/bluehill-payments/vendors/bluehill-payments-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bluehill-payments-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.useBlueHill.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.usebluehill.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.useBlueHill.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.useBlueHill.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.useBlueHill.com/press
- group: start
  title: ''
  type: Login
  url: https://app.usebluehill.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mintlify
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.usebluehill.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.useBlueHill.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.useBlueHill.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usebluehill.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usebluehill.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usebluehill.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/bluehill-payments/security/bluehill-payments-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bluehill-payments-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.useBlueHill.com/
coverage:
  checked: '2026-12-13'
  detail: Provider website has no accessible OpenAPI or other contract files.
  evidence:
  - status: 200
    url: https://www.bluehillpayments.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: BlueHill Payments offers a unified customer operations platform that streamlines support ticket management, client onboarding, project tracking, and team collaboration. Built for SaaS companies, agencies, and professional services, it provides a powerful workspace to improve efficiency and customer experience. The platform enables teams to manage tickets, automate onboarding, track projects, and collaborate effectively, enhancing overall customer satisfaction and operational productivity.
image: https://www.usebluehill.com/opengraph-image?2e4d7a259fba99dd
json_schemas:
- name: DeletePlantsIdResponse
  property_count: 2
  slug: bluehill-payments-delete-plants-id-response
- name: GetPlantsIdResponse
  property_count: 2
  slug: bluehill-payments-get-plants-id-response
- name: GetPlantsResponse
  property_count: 2
  slug: bluehill-payments-get-plants-response
- name: PostPlantsResponse
  property_count: 2
  slug: bluehill-payments-post-plants-response
jsonld:
- class_count: 4
  name: Bluehill Payments Context
  property_count: 6
  slug: bluehill-payments-context
layout: provider
modified: '2026-12-10'
name: BlueHill Payments
nav: Providers
network: true
overview: 'BlueHill Payments is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Success, Onboarding, Support, Customer Operations, and Software-as-a-Service.


  The BlueHill Payments catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BlueHill Payments'' developer surface includes support, pricing, changelog, engineering blog, getting-started guide, documentation, API reference, and 19 more developer resources.'
plans:
- name: BlueHill Payments Plans Pricing
  plan_count: 3
  slug: bluehill-payments-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: BlueHill Payments API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: bluehill-payments-rules
score:
  band: thin
  composite: 38.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 38.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.38
  coverage:
    artifact_dirs: 16
    catalog_earned: 63.8
    catalog_earned_first_party: 12.0
    catalog_gap: 51.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 38.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
  name: BlueHill Payments Domain Security
  slug: bluehill-payments-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bluehill-payments
tags:
- Customer Success
- Onboarding
- Support
- Customer Operations
- Software-as-a-Service
website: https://www.useBlueHill.com/
---
