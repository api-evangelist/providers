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
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for TripleBooks platform, documented at https://docs.triplebooks.com/api. Base URL is https://app.triplebooks.com/api/.
  name: TripleBooks Platform API
  slug: triplebooks-platform-api
- baseURL: https://app.triplebooks.com
  baseurl_source: declared
  description: TripleBooks API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: TripleBooks API
  slug: triplebooks-com-api
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/triplebooks-com/plans/triplebooks-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/triplebooks-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/triplebooks-com/rules/triplebooks-com-rules.yml
  title: ''
  type: Spectral
  url: rules/triplebooks-com-rules.yml
- group: design
  href: https://artifacts.apis.io/triplebooks-com/json-ld/triplebooks-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/triplebooks-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/triplebooks-com/vocabulary/triplebooks-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/triplebooks-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/triplebooks-com/data-model/triplebooks-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/triplebooks-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/triplebooks-com/authentication/triplebooks-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/triplebooks-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/triplebooks-com/conformance/triplebooks-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/triplebooks-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/triplebooks-com/well-known/triplebooks-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/triplebooks-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/triplebooks-com/hosts/triplebooks-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/triplebooks-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/triplebooks-com/vendors/triplebooks-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/triplebooks-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://triplebooks.com/terms
- group: operate
  title: ''
  type: Support
  url: https://triplebooks.com/support
- group: auth
  title: ''
  type: Security
  url: https://triplebooks.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://triplebooks.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://triplebooks.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://triplebooks.com/press
- group: start
  title: ''
  type: Login
  url: https://triplebooks.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mrosendin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://triplebooks.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://triplebooks.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://triplebooks.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.triplebooks.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://docs.triplebooks.com/
- group: auth
  href: https://artifacts.apis.io/triplebooks-com/security/triplebooks-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/triplebooks-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://triplebooks.com/
coverage:
  checked: '2026-11-27'
  detail: OpenAPI spec at https://app.triplebooks.com/api/openapi.json requires authentication (redirects to sign‑in page).
  evidence:
  - status: 200
    url: https://app.triplebooks.com/api/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-27'
description: TripleBooks offers an AI‑operated back‑office platform that automates accounting, invoicing, bill payment, payroll, and cap‑table management on a single ledger. The service records each action with verifiable period‑close certificates and supports multi‑entity groups, intercompany settlements, and consolidated reporting. It is targeted at AI‑native startups, growing businesses, and enterprise‑level firms that need continuous, diligence‑grade books.
image: https://triplebooks.com/opengraph-image
json_schemas:
- name: GetApiExchangeStatsResponse
  property_count: 5
  slug: triplebooks-com-get-api-exchange-stats-response
- name: GetApiHelpdeskTicketsResponse
  property_count: 18
  slug: triplebooks-com-get-api-helpdesk-tickets-response
- name: GetApiHelpdeskTickets497F6Eca62764993Bfeb53Cbbbba6F08Respons
  property_count: 19
  slug: triplebooks-com-get-api-helpdesk-tickets497-f6-eca62764993-bfeb53-cbbbba6-f08-respons
- name: PostApiExchangeAuctionsRequest
  property_count: 6
  slug: triplebooks-com-post-api-exchange-auctions-request
- name: PostApiExchangePutBacksRequest
  property_count: 6
  slug: triplebooks-com-post-api-exchange-put-backs-request
- name: PostApiExchangeReceivablesRequest
  property_count: 7
  slug: triplebooks-com-post-api-exchange-receivables-request
jsonld:
- class_count: 18
  name: Triplebooks Com Context
  property_count: 56
  slug: triplebooks-com-context
layout: provider
modified: '2026-11-27'
name: TripleBooks
nav: Providers
network: true
overview: 'TripleBooks is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Payroll, Invoicing, Cap Table, and Multi-Entity.


  The TripleBooks catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TripleBooks'' developer surface includes authentication, support, pricing, changelog, engineering blog, getting-started guide, documentation, and 18 more developer resources.'
plans:
- name: TripleBooks Plans Pricing
  plan_count: 6
  slug: triplebooks-com-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: TripleBooks API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 2
  slug: triplebooks-com-rules
score:
  band: developing
  composite: 44.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 18.8
      score: 24.3
      weight: 0.15
    base: 44.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.93
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 48.8
    discoverability: 67.9
    operational_transparency: 28.6
  previous_composite: 44.9
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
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
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TripleBooks Authentication
  slug: triplebooks-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TripleBooks Domain Security
  slug: triplebooks-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: triplebooks-com
tags:
- Accounting
- Payroll
- Invoicing
- Cap Table
- Multi-Entity
- Finance Automation
website: https://triplebooks.com/
---
