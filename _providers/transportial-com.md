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
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.transportial.com/api
  baseurl_source: declared
  description: Transportial API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: Transportial API
  slug: transportial-com-api
artifact_total: 14
asyncapis:
- description: ''
  name: Transportial Com Webhooks
  slug: transportial-com-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/transportial-com/plans/transportial-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transportial-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/transportial-com/rules/transportial-com-rules.yml
  title: ''
  type: Spectral
  url: rules/transportial-com-rules.yml
- group: design
  href: https://artifacts.apis.io/transportial-com/json-ld/transportial-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transportial-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/transportial-com/vocabulary/transportial-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transportial-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/transportial-com/asyncapi/transportial-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/transportial-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/transportial-com/data-model/transportial-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transportial-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/transportial-com/changelog/transportial-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/transportial-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/transportial-com/conventions/transportial-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/transportial-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/transportial-com/authentication/transportial-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transportial-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/transportial-com/conformance/transportial-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transportial-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transportial-com/llms/transportial-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transportial-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/transportial-com/well-known/transportial-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/transportial-com-security.txt
- group: agent
  href: https://artifacts.apis.io/transportial-com/well-known/transportial-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transportial-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/transportial-com/hosts/transportial-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transportial-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/transportial-com/vendors/transportial-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transportial-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.transportial.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://transportial.com/en/help
- group: auth
  title: ''
  type: Security
  url: https://transportial.com/en/product/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transportial.com/en/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://transportial.com/en/pricing
- group: auth
  href: https://artifacts.apis.io/transportial-com/security/transportial-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/transportial-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/transportial-com/security/transportial-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transportial-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transportial.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.transportial.com/apis
- group: company
  title: ''
  type: Blog
  url: https://transportial.com/en/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://transportial.com/en/releases
- group: start
  title: ''
  type: DeveloperPortal
  url: https://transportial.com/en/developers
- group: docs
  title: ''
  type: Documentation
  url: https://docs.transportial.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.transportial.com/guides/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Transportial
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.transportial.com/mcp
  - status: 401
    url: https://api.transportial.com/mcp
  - status: 403
    url: https://portal.otms.transportial.com/mcp
  - status: 200
    url: https://transportial.com/
  reason: partner-login
  state: gated
created: '2026-11-26'
description: Transportial provides a transport management system (TMS) for carriers, forwarders, 3PLs and shippers, enabling planning, tracking, automation and invoicing. It offers a free Starter plan and aims to streamline logistics operations across the supply chain.
image: https://transportial.com/og/en.png
json_schemas:
- name: PostTaxrateRequest
  property_count: 2
  slug: transportial-com-post-taxrate-request
- name: PostTaxratesOffsetAmountRequest
  property_count: 2
  slug: transportial-com-post-taxrates-offset-amount-request
- name: PostTransportordersExtendedOffsetAmountRequest
  property_count: 12
  slug: transportial-com-post-transportorders-extended-offset-amount-request
- name: PostTransportordersOffsetAmountRequest
  property_count: 9
  slug: transportial-com-post-transportorders-offset-amount-request
- name: PutConsignmentRequest
  property_count: 2
  slug: transportial-com-put-consignment-request
- name: PutPricingcategoryIdRequest
  property_count: 2
  slug: transportial-com-put-pricingcategory-id-request
jsonld:
- class_count: 54
  name: Transportial Com Context
  property_count: 47
  slug: transportial-com-context
layout: provider
modified: '2026-11-26'
name: Transportial
nav: Providers
network: true
overview: 'Transportial is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Transport, Logistics, TMS, and Software-as-a-Service.


  The Transportial catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Transportial''s developer surface includes changelog, authentication, support, pricing, API reference, engineering blog, documentation, and 23 more developer resources.'
plans:
- name: Transportial Plans Pricing
  plan_count: 3
  slug: transportial-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Transportial API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 2
  slug: transportial-com-rules
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 45.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.57
  coverage:
    artifact_dirs: 23
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 55.8
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Transportial Authentication
  slug: transportial-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Transportial Domain Security
  slug: transportial-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Transportial Vulnerability Disclosure
  slug: transportial-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: transportial-com
tags:
- Transport
- Logistics
- TMS
- Software-as-a-Service
website: https://transportial.com/
---
