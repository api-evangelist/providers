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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Combinely provides AI coworker agents for US accounting firms. Documentation is available at the website but no machine‑readable OpenAPI spec was found.
  name: Combinely API
  slug: combinely-api-2
- baseURL: https://api.papermark.com
  baseurl_source: declared
  description: Combinely API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Combinely API
  slug: combinely-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/combinely/plans/combinely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/combinely-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/combinely/rules/combinely-rules.yml
  title: ''
  type: Spectral
  url: rules/combinely-rules.yml
- group: design
  href: https://artifacts.apis.io/combinely/json-ld/combinely-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/combinely-context.jsonld
- group: design
  href: https://artifacts.apis.io/combinely/vocabulary/combinely-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/combinely-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/combinely/data-model/combinely-data-model.yml
  title: ''
  type: DataModel
  url: data-model/combinely-data-model.yml
- group: design
  href: https://artifacts.apis.io/combinely/conformance/combinely-conformance.yml
  title: ''
  type: Conformance
  url: conformance/combinely-conformance.yml
- group: agent
  href: https://artifacts.apis.io/combinely/well-known/combinely-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/combinely-well-known.yml
- group: other
  href: https://artifacts.apis.io/combinely/hosts/combinely-hosts.yml
  title: ''
  type: Hosts
  url: hosts/combinely-hosts.yml
- group: other
  href: https://artifacts.apis.io/combinely/vendors/combinely-vendors.yml
  title: ''
  type: Vendors
  url: vendors/combinely-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.combinely.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.combinely.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://www.combinely.ai/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.combinely.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.combinely.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.combinely.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.combinely.ai/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.combinely.ai/
- group: auth
  href: https://artifacts.apis.io/combinely/security/combinely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/combinely-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://combinely.ai
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.papermark.com/api/mcp
  - status: 401
    url: https://docs.combinely.ai/api/mcp
  - status: 200
    url: https://combinely.ai
  reason: partner-login
  state: gated
created: '2026-12-14'
description: Combinely provides AI coworker agents for US accounting firms, offering automated bookkeeping, payroll, and tax preparation tools. Their platform, Coco, integrates with existing accounting software to generate draft work that accountants review, aiming to increase efficiency and reduce manual effort. Founded in 2024, Combinely is backed by Y Combinator and focuses on AI-driven solutions for the accounting industry.
image: https://www.combinely.ai/og-coco.png
json_schemas:
- name: GetV1ViewAnalyticsVw3M9KResponse
  property_count: 5
  slug: combinely-get-v1-view-analytics-vw3-m9-kresponse
- name: PostOauthDeviceResponse
  property_count: 6
  slug: combinely-post-oauth-device-response
- name: PostV1DataroomsIdGroupsGidMembersRequest
  property_count: 1
  slug: combinely-post-v1-datarooms-id-groups-gid-members-request
- name: PostV1DocumentsIdVersionsRequest
  property_count: 1
  slug: combinely-post-v1-documents-id-versions-request
- name: PostV1LinksResponse
  property_count: 5
  slug: combinely-post-v1-links-response
- name: PutResponse
  property_count: 1
  slug: combinely-put-response
jsonld:
- class_count: 14
  name: Combinely Context
  property_count: 24
  slug: combinely-context
layout: provider
modified: '2026-12-14'
name: Combinely
nav: Providers
network: true
overview: 'Combinely is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Artificial Intelligence, Automation, Software-as-a-Service, and Fintech.


  The Combinely catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Combinely''s developer surface includes support, signup flow, pricing, engineering blog, documentation, and 14 more developer resources.'
plans:
- name: Combinely Plans Pricing
  plan_count: 7
  slug: combinely-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Combinely API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 4
  slug: combinely-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 34.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.39
  coverage:
    artifact_dirs: 16
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 35.4
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Combinely Domain Security
  slug: combinely-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: combinely
tags:
- Accounting
- Artificial Intelligence
- Automation
- Software-as-a-Service
- Fintech
- Company
website: https://combinely.ai
---
