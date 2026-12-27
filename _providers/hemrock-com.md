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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Hemrock Agentic Access
  operation_count: 32
  slug: hemrock-com-agentic-access
  summary_line: 32 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Access API from Hemrock — 1 operation(s) for access.
  name: Hemrock Access API
  slug: hemrock-com-access-api
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Cap Table API from Hemrock — 2 operation(s) for cap table.
  name: Hemrock Cap Table API
  slug: hemrock-com-cap-table-api
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Compute API from Hemrock — 1 operation(s) for compute.
  name: Hemrock Compute API
  slug: hemrock-com-compute-api
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Ecommerce Forecasting API from Hemrock — 1 operation(s) for ecommerce forecasting.
  name: Hemrock Ecommerce Forecasting API
  slug: hemrock-com-ecommerce-forecasting-api
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Exit Waterfall API from Hemrock — 1 operation(s) for exit waterfall.
  name: Hemrock Exit Waterfall API
  slug: hemrock-com-exit-waterfall-api
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Fund Economics API from Hemrock — 1 operation(s) for fund economics.
  name: Hemrock Fund Economics API
  slug: hemrock-com-fund-economics-api
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Models API from Hemrock — 3 operation(s) for models.
  name: Hemrock Models API
  slug: hemrock-com-models-api
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Results API from Hemrock — 1 operation(s) for results.
  name: Hemrock Results API
  slug: hemrock-com-results-api
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Saas Forecasting API from Hemrock — 1 operation(s) for saas forecasting.
  name: Hemrock Saas Forecasting API
  slug: hemrock-com-saas-forecasting-api
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Unit Economics API from Hemrock — 1 operation(s) for unit economics.
  name: Hemrock Unit Economics API
  slug: hemrock-com-unit-economics-api
- baseURL: https://api.hemrock.com/v1
  baseurl_source: declared
  description: The Usage API from Hemrock — 1 operation(s) for usage.
  name: Hemrock Usage API
  slug: hemrock-com-usage-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/hemrock-com/capabilities/hemrock-com-capability-edges.yml
  title: Hemrock Business Capability Map
  type: CapabilityMap
  url: capabilities/hemrock-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hemrock-com/agentic-access/hemrock-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hemrock-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hemrock-com/plans/hemrock-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hemrock-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hemrock-com/rules/hemrock-com-rules.yml
  title: ''
  type: Spectral
  url: rules/hemrock-com-rules.yml
- group: design
  href: https://artifacts.apis.io/hemrock-com/json-ld/hemrock-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hemrock-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/hemrock-com/vocabulary/hemrock-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hemrock-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hemrock-com/data-model/hemrock-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hemrock-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hemrock-com/changelog/hemrock-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hemrock-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/hemrock-com/conventions/hemrock-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/hemrock-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/hemrock-com/conventions/hemrock-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hemrock-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/hemrock-com/security/hemrock-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hemrock-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/hemrock-com/errors/hemrock-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hemrock-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hemrock-com/conformance/hemrock-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hemrock-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hemrock-com/llms/hemrock-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hemrock-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/hemrock-com/well-known/hemrock-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hemrock-com-security.txt
- group: auth
  href: https://artifacts.apis.io/hemrock-com/well-known/hemrock-com-hemrock-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hemrock-com-hemrock-security.txt
- group: auth
  href: https://artifacts.apis.io/hemrock-com/well-known/hemrock-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hemrock-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/hemrock-com/well-known/hemrock-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hemrock-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/hemrock-com/hosts/hemrock-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hemrock-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/hemrock-com/vendors/hemrock-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hemrock-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.hemrock.com/support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tdavidson
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.hemrock.com/dashboard/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hemrock.com/cap-table/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.hemrock.com/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://www.hemrock.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/hemrock-com/authentication/hemrock-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hemrock-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hemrock-com/security/hemrock-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hemrock-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hemrock-com/security/hemrock-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hemrock-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hemrock.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.hemrock.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.hemrock.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.hemrock.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hemrock.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hemrock.com/privacy
created: '2026-11-11'
description: Hemrock provides open-source finance software for founders and funds, offering financial models, AI‑assisted tools, workshops, and hands‑on help. Since 2005 the platform has served over 56 k founders and investors, delivering customizable models, data integrations, and community‑driven resources to streamline fundraising, budgeting, and financial planning.
json_schemas:
- name: AccessResponse
  property_count: 1
  slug: hemrock-com-access-response
- name: ComputeRequest
  property_count: 1
  slug: hemrock-com-compute-request
- name: ComputeResponse
  property_count: 2
  slug: hemrock-com-compute-response
- name: FundComputeRequest
  property_count: 6
  slug: hemrock-com-fund-compute-request
- name: FundResultResponse
  property_count: 2
  slug: hemrock-com-fund-result-response
- name: WaterfallComputeRequest
  property_count: 2
  slug: hemrock-com-waterfall-compute-request
jsonld:
- class_count: 26
  name: Hemrock Com Context
  property_count: 97
  slug: hemrock-com-context
layout: provider
modified: '2026-11-11'
name: Hemrock
nav: Providers
network: true
overview: 'Hemrock publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Access API, Cap Table API, Compute API, and 8 more. Tagged areas include Finance, Open Source, Artificial Intelligence, Modeling, and Community.


  The Hemrock catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hemrock''s developer surface includes changelog, support, getting-started guide, API reference, authentication, documentation, pricing, and 28 more developer resources.'
plans:
- name: Hemrock Plans Pricing
  plan_count: 6
  slug: hemrock-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Hemrock API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 1
  slug: hemrock-com-rules
score:
  band: strong
  composite: 56.8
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
    base: 55.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.78
  coverage:
    artifact_dirs: 27
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 71.5
    developer_ergonomics: 55.8
    discoverability: 80.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hemrock-com/hemrock-com-2026-12-08T214355.png
security:
- kind: authentication
  name: Hemrock Authentication
  slug: hemrock-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hemrock Domain Security
  slug: hemrock-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hemrock Vulnerability Disclosure
  slug: hemrock-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hemrock-com
tags:
- Finance
- Open Source
- Artificial Intelligence
- Modeling
- Community
- Company
website: https://www.hemrock.com/
---
