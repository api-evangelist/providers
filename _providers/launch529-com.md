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
    operation_distinctiveness: false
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
  score: 37.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Launch529 platform, documented at the developer portal.
  name: Launch529 API
  slug: launch529-api
- description: 'Launch529 API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: Launch529 API
  slug: launch529-com-api
artifact_total: 10
asyncapis:
- description: ''
  name: Launch529 Com Webhooks
  slug: launch529-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/launch529-com/plans/launch529-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/launch529-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/launch529-com/rules/launch529-com-rules.yml
  title: ''
  type: Spectral
  url: rules/launch529-com-rules.yml
- group: design
  href: https://artifacts.apis.io/launch529-com/json-ld/launch529-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/launch529-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/launch529-com/vocabulary/launch529-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/launch529-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/launch529-com/asyncapi/launch529-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/launch529-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/launch529-com/data-model/launch529-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/launch529-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/launch529-com/security/launch529-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/launch529-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/launch529-com/authentication/launch529-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/launch529-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/launch529-com/conformance/launch529-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/launch529-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/launch529-com/llms/launch529-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/launch529-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/launch529-com/well-known/launch529-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/launch529-com-security.txt
- group: agent
  href: https://artifacts.apis.io/launch529-com/well-known/launch529-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/launch529-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/launch529-com/hosts/launch529-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/launch529-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/launch529-com/vendors/launch529-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/launch529-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://launch529.com/support
- group: start
  title: ''
  type: SignUp
  url: https://launch529.com/signup
- group: docs
  title: ''
  type: APIReference
  url: https://launch529.com/connect/developers
- group: auth
  href: https://artifacts.apis.io/launch529-com/security/launch529-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/launch529-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/launch529-com/security/launch529-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/launch529-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://launch529.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://launch529.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://launch529.com/terms
- group: company
  title: ''
  type: Blog
  url: https://launch529.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://launch529.com/pricing
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://launch529.com/api/mcp
  - status: 200
    url: https://launch529.com/
  reason: partner-login
  state: gated
created: '2026-11-14'
description: Launch529 provides a 529 college savings planner and tracker platform for families. It offers tools to set savings goals, track expenses, ensure IRS compliance, and visualize college costs across schools. The service includes AI‑assisted planning, expense logging via photo, text or voice, and a dashboard for monitoring progress. Free tier available with premium Pro plans.
image: https://launch529.com/opengraph-image
json_schemas:
- name: PostApiV1ToolsAddPlannedChildRequest
  property_count: 2
  slug: launch529-com-post-api-v1-tools-add-planned-child-request
jsonld:
- class_count: 1
  name: Launch529 Com Context
  property_count: 2
  slug: launch529-com-context
layout: provider
modified: '2026-11-14'
name: Launch529
nav: Providers
network: true
overview: 'Launch529 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include 529 Savings, College Savings Planner, Expense Tracking, and IRS Compliance.


  The Launch529 catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Launch529''s developer surface includes authentication, support, signup flow, API reference, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Launch529 Plans Pricing
  plan_count: 2
  slug: launch529-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Launch529 API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: launch529-com-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 18.4
      score: 32.0
      weight: 0.15
    base: 33.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.7
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.2
    catalog_earned_first_party: 8.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 25.9
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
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
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/launch529-com/launch529-com-2026-12-08T224012.png
security:
- kind: authentication
  name: Launch529 Authentication
  slug: launch529-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Launch529 Domain Security
  slug: launch529-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Launch529 Vulnerability Disclosure
  slug: launch529-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: launch529-com
tags:
- 529 Savings
- College Savings Planner
- Expense Tracking
- IRS Compliance
website: https://launch529.com/
---
