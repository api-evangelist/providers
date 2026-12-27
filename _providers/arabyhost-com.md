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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
  score: 45.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: ArabyHost Domain Reseller API Agentic Access
  operation_count: 23
  slug: arabyhost-com-agentic-access
  summary_line: 23 operations · 12 acting
api_count: 1
apis:
- baseURL: https://panel.arabyhost.com/api/partner/v1
  baseurl_source: declared
  description: Balance, prices and your default pointing.
  name: ArabyHost Domain Reseller API Account API
  slug: arabyhost-com-account-api
- baseURL: https://panel.arabyhost.com/api/partner/v1
  baseurl_source: declared
  description: Check, register, transfer, renew and manage names.
  name: ArabyHost Domain Reseller API Domains API
  slug: arabyhost-com-domains-api
- baseURL: https://panel.arabyhost.com/api/partner/v1
  baseurl_source: declared
  description: What was bought and what it cost.
  name: ArabyHost Domain Reseller API Orders API
  slug: arabyhost-com-orders-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/arabyhost-com/agentic-access/arabyhost-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/arabyhost-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/arabyhost-com/plans/arabyhost-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/arabyhost-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/arabyhost-com/rules/arabyhost-com-rules.yml
  title: ''
  type: Spectral
  url: rules/arabyhost-com-rules.yml
- group: design
  href: https://artifacts.apis.io/arabyhost-com/json-ld/arabyhost-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/arabyhost-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/arabyhost-com/vocabulary/arabyhost-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/arabyhost-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/arabyhost-com/data-model/arabyhost-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/arabyhost-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/arabyhost-com/errors/arabyhost-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/arabyhost-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/arabyhost-com/conformance/arabyhost-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arabyhost-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/arabyhost-com/llms/arabyhost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arabyhost-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/arabyhost-com/well-known/arabyhost-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/arabyhost-com-security.txt
- group: agent
  href: https://artifacts.apis.io/arabyhost-com/well-known/arabyhost-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arabyhost-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/arabyhost-com/hosts/arabyhost-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/arabyhost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/arabyhost-com/vendors/arabyhost-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/arabyhost-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://arabyhost.com/en/legal/terms/
- group: operate
  title: ''
  type: Support
  url: https://arabyhost.com/en/help/
- group: auth
  title: ''
  type: Security
  url: https://arabyhost.com/legal/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://arabyhost.com/en/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://arabyhost.com/en/pricing/
- group: start
  title: ''
  type: Login
  url: https://panel.arabyhost.com/login
- group: auth
  href: https://artifacts.apis.io/arabyhost-com/authentication/arabyhost-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/arabyhost-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/arabyhost-com/security/arabyhost-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/arabyhost-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/arabyhost-com/security/arabyhost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arabyhost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://arabyhost.com/en/domain-reseller/
- group: docs
  title: ''
  type: Documentation
  url: https://arabyhost.com/en/domain-reseller/docs/
created: '2026-12-23'
description: ArabyHost provides a Domain Reseller API that enables partners to check domain name availability, retrieve pricing, and perform registration, renewal, transfer, and management of domains on behalf of their clients. Launched in November 2026, the service targets web hosts and developers in Egypt and the broader Arab region, offering prepaid balances in EGP or USD without subscription fees. The API is documented at https://arabyhost.com/en/domain-reseller/ and aims to simplify domain operations for resellers.
image: https://arabyhost.com/og/p/en/sell/home.png
json_schemas:
- name: Account
  property_count: 7
  slug: arabyhost-com-account
- name: Availability
  property_count: 7
  slug: arabyhost-com-availability
- name: Contact
  property_count: 9
  slug: arabyhost-com-contact
- name: DnsRecord
  property_count: 5
  slug: arabyhost-com-dns-record
- name: Domain
  property_count: 8
  slug: arabyhost-com-domain
- name: Order
  property_count: 12
  slug: arabyhost-com-order
jsonld:
- class_count: 13
  name: Arabyhost Com Context
  property_count: 54
  slug: arabyhost-com-context
layout: provider
modified: '2026-12-23'
name: ArabyHost Domain Reseller API
nav: Providers
network: true
overview: 'ArabyHost Domain Reseller API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Domains API, and Orders API. Tagged areas include Company, Domain Reseller, Egypt, and Arab Region.


  The ArabyHost Domain Reseller API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ArabyHost Domain Reseller API''s developer surface includes support, pricing, authentication, documentation, and 20 more developer resources.'
plans:
- name: ArabyHost Domain Reseller API Plans Pricing
  plan_count: 7
  slug: arabyhost-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: ArabyHost Domain Reseller API API Rules
  rule_count: 64
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 4
  slug: arabyhost-com-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.87
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 73.5
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ArabyHost Domain Reseller API Authentication
  slug: arabyhost-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ArabyHost Domain Reseller API Domain Security
  slug: arabyhost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ArabyHost Domain Reseller API Vulnerability Disclosure
  slug: arabyhost-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: arabyhost-com
tags:
- Company
- Domain Reseller
- Egypt
- Arab Region
website: https://arabyhost.com/en/domain-reseller/
---
