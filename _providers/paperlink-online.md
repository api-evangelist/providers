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
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PaperLink Public REST API for managing products and documents.
  name: PaperLink API
  slug: paperlink-api
- baseURL: https://app.paperlink.online/api/v1
  baseurl_source: declared
  description: PaperLink Public REST API for managing products and documents.
  name: PaperLink API V1 API
  slug: paperlink-api-v1-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/paperlink-online/plans/paperlink-online-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paperlink-online-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paperlink-online/rules/paperlink-online-rules.yml
  title: ''
  type: Spectral
  url: rules/paperlink-online-rules.yml
- group: design
  href: https://artifacts.apis.io/paperlink-online/json-ld/paperlink-online-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/paperlink-online-context.jsonld
- group: design
  href: https://artifacts.apis.io/paperlink-online/vocabulary/paperlink-online-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/paperlink-online-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/paperlink-online/data-model/paperlink-online-data-model.yml
  title: ''
  type: DataModel
  url: data-model/paperlink-online-data-model.yml
- group: design
  href: https://artifacts.apis.io/paperlink-online/conventions/paperlink-online-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/paperlink-online-conventions.yml
- group: design
  href: https://artifacts.apis.io/paperlink-online/conventions/paperlink-online-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paperlink-online-conventions.yml
- group: auth
  href: https://artifacts.apis.io/paperlink-online/authentication/paperlink-online-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paperlink-online-authentication.yml
- group: design
  href: https://artifacts.apis.io/paperlink-online/errors/paperlink-online-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/paperlink-online-problem-types.yml
- group: design
  href: https://artifacts.apis.io/paperlink-online/conformance/paperlink-online-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paperlink-online-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paperlink-online/llms/paperlink-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paperlink-online-llms.txt
- group: other
  href: https://artifacts.apis.io/paperlink-online/a2a/paperlink-online-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/paperlink-online-a2a.yml
- group: agent
  href: https://artifacts.apis.io/paperlink-online/well-known/paperlink-online-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paperlink-online-well-known.yml
- group: other
  href: https://artifacts.apis.io/paperlink-online/hosts/paperlink-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paperlink-online-hosts.yml
- group: other
  href: https://artifacts.apis.io/paperlink-online/vendors/paperlink-online-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paperlink-online-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.paperlink.online/en/help
- group: auth
  title: ''
  type: Security
  url: https://www.paperlink.online/en/help/category/security
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paperlink.online/en/pricing
- group: start
  title: ''
  type: Login
  url: https://app.paperlink.online/en/auth/signin
- group: company
  title: ''
  type: Blog
  url: https://www.paperlink.online/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.paperlink.online/en/help/category/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developers.paperlink.online/llms.txt
- group: auth
  href: https://artifacts.apis.io/paperlink-online/security/paperlink-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paperlink-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paperlink.online/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.paperlink.online
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paperlink.online
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paperlink.online/en/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paperlink.online/en/terms
- group: docs
  title: ''
  type: Documentation
  url: https://developers.paperlink.online
- group: agent
  title: ''
  type: llms.txt
  url: https://www.paperlink.online/llms.txt
created: '2026-11-20'
description: PaperLink provides document analytics and secure sharing for businesses, enabling users to track who views their documents, which pages attract attention, and when recipients return. The platform offers features like built-in invoicing, data rooms, and customizable sharing links, supporting teams in sales, fundraising, and M&A processes. It emphasizes security with AES-256 encryption, SOC 2 Type II compliance in progress, and SSO integration, catering to both solo users and enterprises.
image: https://www.paperlink.online/en/opengraph-image?58dc1db00117607c
json_schemas:
- name: CreateProductRequest
  property_count: 8
  slug: paperlink-online-create-product-request
- name: ProductListResponse
  property_count: 1
  slug: paperlink-online-product-list-response
- name: ProductResponse
  property_count: 1
  slug: paperlink-online-product-response
- name: UpdateProductRequest
  property_count: 8
  slug: paperlink-online-update-product-request
jsonld:
- class_count: 6
  name: Paperlink Online Context
  property_count: 14
  slug: paperlink-online-context
layout: provider
modified: '2026-11-20'
name: PaperLink
nav: Providers
network: true
overview: 'PaperLink publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Document Analytics, Secure Sharing, Software-as-a-Service, Sales Enablement, and Data Security.


  The PaperLink catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PaperLink''s developer surface includes authentication, support, pricing, engineering blog, getting-started guide, API reference, documentation, and 23 more developer resources.'
plans:
- name: PaperLink Plans Pricing
  plan_count: 4
  slug: paperlink-online-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: PaperLink API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: paperlink-online-rules
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 67.5
    developer_ergonomics: 55.8
    discoverability: 73.2
    operational_transparency: 16.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PaperLink Authentication
  slug: paperlink-online-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PaperLink Domain Security
  slug: paperlink-online-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paperlink-online
tags:
- Document Analytics
- Secure Sharing
- Software-as-a-Service
- Sales Enablement
- Data Security
website: https://paperlink.online/
---
