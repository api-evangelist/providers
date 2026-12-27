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
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing a user's cards, assistants, and presence.
  name: Pending You Person API
  slug: pending-you-person-api
- baseURL: https://www.pendingyou.com
  baseurl_source: declared
  description: 'The person API lets an app act as the person who signs it in: list the cards their assistants ask them, show one, answer it, write to its assistant, put it in Later, hand it to another assistant, see '
  name: Pending You person API V1 API
  slug: pending-you-person-api-v1-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/pendingyou-com/plans/pendingyou-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pendingyou-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pendingyou-com/rules/pendingyou-com-rules.yml
  title: ''
  type: Spectral
  url: rules/pendingyou-com-rules.yml
- group: design
  href: https://artifacts.apis.io/pendingyou-com/json-ld/pendingyou-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pendingyou-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/pendingyou-com/vocabulary/pendingyou-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pendingyou-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pendingyou-com/data-model/pendingyou-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pendingyou-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/pendingyou-com/conventions/pendingyou-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pendingyou-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pendingyou-com/conventions/pendingyou-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pendingyou-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/pendingyou-com/errors/pendingyou-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pendingyou-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pendingyou-com/conformance/pendingyou-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pendingyou-com-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pendingyou-com/well-known/pendingyou-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pendingyou-com-security.txt
- group: auth
  href: https://artifacts.apis.io/pendingyou-com/well-known/pendingyou-com-pendingyou-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pendingyou-com-pendingyou-security.txt
- group: agent
  href: https://artifacts.apis.io/pendingyou-com/well-known/pendingyou-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pendingyou-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pendingyou-com/hosts/pendingyou-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pendingyou-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pendingyou-com/vendors/pendingyou-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pendingyou-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pendingyou.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.pendingyou.com/help
- group: auth
  title: ''
  type: Security
  url: https://www.pendingyou.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pendingyou.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pendingyou.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.pendingyou.com/signin
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/recordplane
- group: start
  title: ''
  type: GettingStarted
  url: https://www.pendingyou.com/onboarding
- group: docs
  title: ''
  type: APIReference
  url: https://www.pendingyou.com/docs/api
- group: auth
  href: https://artifacts.apis.io/pendingyou-com/security/pendingyou-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pendingyou-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pendingyou-com/security/pendingyou-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pendingyou-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.pendingyou.com/
created: '2026-11-20'
description: Pending You is an AI‑assistant platform that centralises all of your AI‑driven workflows in one place. Users can ask questions, receive answers on phone or desktop, and integrate responses into their own assistants. The service promises a unified hub for AI prompts, answers, and management, targeting both personal and enterprise productivity.
image: https://www.pendingyou.com/share/home.png
json_schemas:
- name: AnswerRequest
  property_count: 15
  slug: pendingyou-com-answer-request
- name: ClientConfig
  property_count: 7
  slug: pendingyou-com-client-config
- name: FocusRequest
  property_count: 2
  slug: pendingyou-com-focus-request
- name: Me
  property_count: 4
  slug: pendingyou-com-me
- name: NotifySettings
  property_count: 5
  slug: pendingyou-com-notify-settings
- name: Snapshot
  property_count: 16
  slug: pendingyou-com-snapshot
jsonld:
- class_count: 77
  name: Pendingyou Com Context
  property_count: 262
  slug: pendingyou-com-context
layout: provider
modified: '2026-11-20'
name: Pending You
nav: Providers
network: true
overview: 'Pending You publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including person API V1 API, and 1 more. Tagged areas include Company, Artificial Intelligence, Assistant, Productivity, and Platform.


  The Pending You catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pending You''s developer surface includes support, pricing, getting-started guide, API reference, and 22 more developer resources.'
plans:
- name: Pending You Plans Pricing
  plan_count: 2
  slug: pendingyou-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Pending You API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 5
  slug: pendingyou-com-rules
score:
  band: developing
  composite: 44.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.05
  coverage:
    artifact_dirs: 19
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.1
  provenance:
    conformance: derived
    mcp: derived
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
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Pending You Domain Security
  slug: pendingyou-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pending You Vulnerability Disclosure
  slug: pendingyou-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pendingyou-com
tags:
- Company
- Artificial Intelligence
- Assistant
- Productivity
- Platform
website: https://www.pendingyou.com/
---
