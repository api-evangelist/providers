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
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.zipbooks.com
  baseurl_source: declared
  description: ZipBooks API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-25); not the provider's own document.
  name: ZipBooks API
  slug: zipbooks-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/zipbooks/plans/zipbooks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zipbooks-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zipbooks/rules/zipbooks-rules.yml
  title: ''
  type: Spectral
  url: rules/zipbooks-rules.yml
- group: design
  href: https://artifacts.apis.io/zipbooks/json-ld/zipbooks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zipbooks-context.jsonld
- group: design
  href: https://artifacts.apis.io/zipbooks/vocabulary/zipbooks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zipbooks-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zipbooks/data-model/zipbooks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zipbooks-data-model.yml
- group: design
  href: https://artifacts.apis.io/zipbooks/conformance/zipbooks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zipbooks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zipbooks/llms/zipbooks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zipbooks-llms.txt
- group: auth
  href: https://artifacts.apis.io/zipbooks/well-known/zipbooks-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zipbooks-help-security.txt
- group: agent
  href: https://artifacts.apis.io/zipbooks/well-known/zipbooks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zipbooks-well-known.yml
- group: other
  href: https://artifacts.apis.io/zipbooks/hosts/zipbooks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zipbooks-hosts.yml
- group: other
  href: https://artifacts.apis.io/zipbooks/vendors/zipbooks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zipbooks-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zipbooks.com/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://help.zipbooks.com/en/
- group: auth
  title: ''
  type: Security
  url: https://zipbooks.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zipbooks.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://zipbooks.com/pricing/
- group: other
  title: ''
  type: Leadership
  url: https://zipbooks.com/billing-software/team/
- group: company
  title: ''
  type: Blog
  url: https://zipbooks.com/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zipbooks.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ZipBooks
- group: auth
  href: https://artifacts.apis.io/zipbooks/security/zipbooks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zipbooks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zipbooks.com
coverage:
  checked: '2026-12-25'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL spec found on api.zipbooks.com or documentation sites.
  evidence:
  - status: 404
    url: https://api.zipbooks.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: ZipBooks provides simple, beautiful, and powerful accounting software for small businesses, offering invoicing, billing, expense tracking, and financial intelligence. The platform automates invoicing, supports multiple payment methods, and delivers insightful reports to help businesses manage cash flow and grow efficiently. With a focus on ease of use, ZipBooks aims to streamline accounting tasks, reduce manual effort, and provide real‑time financial visibility for entrepreneurs and freelancers.
json_schemas:
- name: PostV2AuthLoginRequest
  property_count: 2
  slug: zipbooks-post-v2-auth-login-request
- name: PostV2AuthLoginResponse
  property_count: 1
  slug: zipbooks-post-v2-auth-login-response
jsonld:
- class_count: 2
  name: Zipbooks Context
  property_count: 3
  slug: zipbooks-context
layout: provider
modified: '2026-12-25'
name: ZipBooks
nav: Providers
network: true
overview: 'ZipBooks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Invoicing, Billing, Expense Management, and Small Business.


  The ZipBooks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ZipBooks'' developer surface includes support, pricing, engineering blog, documentation, and 18 more developer resources.'
plans:
- name: ZipBooks Plans Pricing
  plan_count: 4
  slug: zipbooks-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: ZipBooks API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: zipbooks-rules
score:
  band: thin
  composite: 32.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 32.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.87
  coverage:
    artifact_dirs: 17
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 16.3
    discoverability: 82.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ZipBooks Domain Security
  slug: zipbooks-domain-security
  summary_line: TLSv1.2 · DMARC
slug: zipbooks
tags:
- Accounting
- Invoicing
- Billing
- Expense Management
- Small Business
website: https://zipbooks.com
---
