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
    pagination_ratio: partial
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
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Riddle API provides programmatic access to create, manage and retrieve quizzes, polls, forms, predictors, leaderboards and other interactive content. The documentation is available at the developer po
  name: Riddle API
  slug: riddle-api
- description: 'Riddle API as documented publicly: 13 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Riddle API
  slug: riddle-com-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/riddle-com/plans/riddle-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/riddle-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/riddle-com/rules/riddle-com-rules.yml
  title: ''
  type: Spectral
  url: rules/riddle-com-rules.yml
- group: design
  href: https://artifacts.apis.io/riddle-com/json-ld/riddle-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/riddle-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/riddle-com/vocabulary/riddle-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/riddle-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/riddle-com/data-model/riddle-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/riddle-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.riddle.com/
- group: auth
  href: https://artifacts.apis.io/riddle-com/security/riddle-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/riddle-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/riddle-com/conformance/riddle-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/riddle-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/riddle-com/llms/riddle-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/riddle-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/riddle-com/well-known/riddle-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riddle-com-security.txt
- group: auth
  href: https://artifacts.apis.io/riddle-com/well-known/riddle-com-riddle-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/riddle-com-riddle-security.txt
- group: agent
  href: https://artifacts.apis.io/riddle-com/well-known/riddle-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/riddle-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/riddle-com/hosts/riddle-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/riddle-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.riddle.com/legal/terms
- group: start
  title: ''
  type: Login
  url: https://www.riddle.com/creator/login
- group: auth
  href: https://artifacts.apis.io/riddle-com/security/riddle-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/riddle-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/riddle-com/security/riddle-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/riddle-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/riddle-com/security/riddle-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/riddle-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://riddle.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.riddle.com/help
- group: docs
  title: ''
  type: Documentation
  url: https://www.riddle.com/help/api
- group: docs
  title: ''
  type: APIReference
  url: https://www.riddle.com/help/api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.riddle.com/help/api
- group: operate
  title: ''
  type: Support
  url: https://www.riddle.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.riddle.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.riddle.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.riddle.com/resources/data-privacy
created: '2026-11-23'
description: Riddle provides a comprehensive quiz‑making and engagement platform that enables publishers, brands, agencies, and sports teams to create interactive content such as trivia quizzes, personality quizzes, surveys, forms, predictors, leaderboards, minigames, and stories. The service focuses on boosting user engagement, generating leads, and monetizing through sponsored content and ads, while offering data‑privacy compliance, ISO‑27001 certification, and WCAG 2.2 accessibility. Riddle’s platform supports zero‑party data collection and integrates with marketing tools, making it a versatile solution for audience interaction and revenue growth.
image: https://cdn.riddle.com/website/riddle-purple-square.png
json_schemas:
- name: GetQuestionBankQuestionbankidItemsResponse
  property_count: 5
  slug: riddle-com-get-question-bank-questionbankid-items-response
- name: GetQuestionBankTemplateListResponse
  property_count: 18
  slug: riddle-com-get-question-bank-template-list-response
- name: GetRiddleBuilderUuidResponse
  property_count: 6
  slug: riddle-com-get-riddle-builder-uuid-response
- name: PostRiddleBuilderResponse
  property_count: 6
  slug: riddle-com-post-riddle-builder-response
- name: PostRiddleBuilderValidateResponse
  property_count: 5
  slug: riddle-com-post-riddle-builder-validate-response
- name: PutRiddleBuilderUuidResponse
  property_count: 6
  slug: riddle-com-put-riddle-builder-uuid-response
jsonld:
- class_count: 13
  name: Riddle Com Context
  property_count: 16
  slug: riddle-com-context
layout: provider
modified: '2026-11-23'
name: Riddle
nav: Providers
network: true
overview: 'Riddle is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Quiz, Engagement, Marketing, Interactive Content, and Software-as-a-Service.


  The Riddle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Riddle''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Riddle Plans Pricing
  plan_count: 6
  slug: riddle-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Riddle API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: riddle-com-rules
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    base: 43.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.84
  coverage:
    artifact_dirs: 19
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 27.4
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.8
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Riddle Domain Security
  slug: riddle-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Riddle Vulnerability Disclosure
  slug: riddle-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Riddle Trust Center
  slug: riddle-com-trust-center
  summary_line: ISO 27001, GDPR
slug: riddle-com
tags:
- Quiz
- Engagement
- Marketing
- Interactive Content
- Software-as-a-Service
website: https://riddle.com/
---
