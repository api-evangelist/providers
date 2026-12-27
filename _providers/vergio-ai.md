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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://vergio.ai
  baseurl_source: declared
  description: Vergio API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Vergio API
  slug: vergio-ai-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/vergio-ai/plans/vergio-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vergio-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vergio-ai/rules/vergio-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vergio-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vergio-ai/json-ld/vergio-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vergio-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vergio-ai/vocabulary/vergio-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vergio-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vergio-ai/data-model/vergio-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vergio-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vergio-ai/changelog/vergio-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vergio-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/vergio-ai/conventions/vergio-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vergio-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/vergio-ai/conventions/vergio-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vergio-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vergio-ai/security/vergio-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/vergio-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vergio-ai/authentication/vergio-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vergio-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/vergio-ai/conformance/vergio-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vergio-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vergio-ai/llms/vergio-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vergio-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/vergio-ai/well-known/vergio-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vergio-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/vergio-ai/well-known/vergio-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vergio-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vergio-ai/hosts/vergio-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vergio-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vergio-ai/vendors/vergio-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vergio-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vergio.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vergio.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://vergio.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://vergio.ai/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://vergio.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://vergio.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://vergio.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://vergio.ai/docs/getting-started/key-concepts
- group: docs
  title: ''
  type: APIReference
  url: https://vergio.ai/docs/api
- group: auth
  href: https://artifacts.apis.io/vergio-ai/security/vergio-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vergio-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vergio-ai/security/vergio-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vergio-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vergio.ai/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://vergio.ai/api/mcp
  - status: 200
    url: https://vergio.ai/
  reason: partner-login
  state: gated
created: '2026-11-27'
description: Vergio provides a growth engine for Shopify agencies, delivering real-time prospect lists of merchants ready to spend. By monitoring millions of Shopify stores, Vergio surfaces in‑market accounts, offers detailed growth reports, and automates outreach workflows, helping agencies focus on high‑intent prospects without cold‑calling waste.
image: https://vergio.ai/opengraph-image
json_schemas:
- name: DeleteApiV1DealsB7C9A2E1000040008000000000000000Response
  property_count: 2
  slug: vergio-ai-delete-api-v1-deals-b7-c9-a2-e1000040008000000000000000-response
- name: GetApiV1DealsResponse
  property_count: 2
  slug: vergio-ai-get-api-v1-deals-response
- name: PatchApiV1DealsB7C9A2E1000040008000000000000000Response
  property_count: 1
  slug: vergio-ai-patch-api-v1-deals-b7-c9-a2-e1000040008000000000000000-response
- name: PatchDealsIdRequest
  property_count: 9
  slug: vergio-ai-patch-deals-id-request
- name: PostAccountsStoreidContactsRequest
  property_count: 9
  slug: vergio-ai-post-accounts-storeid-contacts-request
- name: PostApiV1DealsResponse
  property_count: 2
  slug: vergio-ai-post-api-v1-deals-response
jsonld:
- class_count: 39
  name: Vergio Ai Context
  property_count: 51
  slug: vergio-ai-context
layout: provider
modified: '2026-11-27'
name: Vergio
nav: Providers
network: true
overview: 'Vergio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Shopify, Growth Engine, Marketing Automation, B2B, and Software-as-a-Service.


  The Vergio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vergio''s developer surface includes changelog, authentication, pricing, documentation, engineering blog, getting-started guide, API reference, and 21 more developer resources.'
plans:
- name: Vergio Plans Pricing
  plan_count: 3
  slug: vergio-ai-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Vergio API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: vergio-ai-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 42.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.9
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 41.9
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.9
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vergio Authentication
  slug: vergio-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vergio Domain Security
  slug: vergio-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vergio Vulnerability Disclosure
  slug: vergio-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vergio-ai
tags:
- Shopify
- Growth Engine
- Marketing Automation
- B2B
- Software-as-a-Service
website: https://vergio.ai/
---
