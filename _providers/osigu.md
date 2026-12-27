---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Osigu Agentic Access
  operation_count: 46
  slug: osigu-agentic-access
  summary_line: 46 operations · 21 acting
api_count: 10
apis:
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Account Receivables API from Osigu, for account receivables.
  name: Osigu Account Receivables API
  slug: osigu-account-receivables-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Accounts Receivable API from Osigu, for accounts receivable.
  name: Osigu Accounts Receivable API
  slug: osigu-accounts-receivable-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Arc API from Osigu, for arc.
  name: Osigu Arc API
  slug: osigu-arc-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Cashout Requests API from Osigu, for cashout requests.
  name: Osigu Cashout Requests API
  slug: osigu-cashout-requests-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Charges API from Osigu, for charges.
  name: Osigu Charges API
  slug: osigu-charges-api
- baseURL: https://payer-domain-name.com/webhooks
  baseurl_source: declared
  description: The Claims API from Osigu, for claims.
  name: Osigu Claims API
  slug: osigu-claims-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Countries API from Osigu, for countries.
  name: Osigu Countries API
  slug: osigu-countries-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Documents API from Osigu, for documents.
  name: Osigu Documents API
  slug: osigu-documents-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: Identify interactions between drug ingredients using chatGPT API
  name: Osigu Drugs Interactions API
  slug: osigu-drugs-interactions-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Ehr API from Osigu, for ehr.
  name: Osigu Ehr API
  slug: osigu-ehr-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Oauth API from Osigu, for oauth.
  name: Osigu OAuth API
  slug: osigu-oauth-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Providers API from Osigu, for providers.
  name: Osigu Providers API
  slug: osigu-providers-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Registration Requests API from Osigu, for registration requests.
  name: Osigu Registration Requests API
  slug: osigu-registration-requests-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Settlements API from Osigu, for settlements.
  name: Osigu Settlements API
  slug: osigu-settlements-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Sponsors API from Osigu, for sponsors.
  name: Osigu Sponsors API
  slug: osigu-sponsors-api
- baseURL: https://sandbox.osigu.com/medical-catalogs
  baseurl_source: declared
  description: The Support Files API from Osigu, for support files.
  name: Osigu Support Files API
  slug: osigu-support-files-api
artifact_total: 27
asyncapis:
- description: ''
  name: Osigu Webhooks
  slug: osigu-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/osigu/agentic-access/osigu-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/osigu-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/osigu/rate-limits/osigu-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/osigu-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/osigu/rules/osigu-rules.yml
  title: ''
  type: Spectral
  url: rules/osigu-rules.yml
- group: design
  href: https://artifacts.apis.io/osigu/json-ld/osigu-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/osigu-context.jsonld
- group: design
  href: https://artifacts.apis.io/osigu/vocabulary/osigu-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/osigu-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/osigu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/osigu/asyncapi/osigu-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/osigu-webhooks.yml
- group: design
  href: https://artifacts.apis.io/osigu/data-model/osigu-data-model.yml
  title: ''
  type: DataModel
  url: data-model/osigu-data-model.yml
- group: design
  href: https://artifacts.apis.io/osigu/conventions/osigu-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osigu-conventions.yml
- group: auth
  href: https://artifacts.apis.io/osigu/authentication/osigu-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osigu-authentication.yml
- group: design
  href: https://artifacts.apis.io/osigu/errors/osigu-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/osigu-problem-types.yml
- group: design
  href: https://artifacts.apis.io/osigu/conformance/osigu-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osigu-conformance.yml
- group: agent
  href: https://artifacts.apis.io/osigu/llms/osigu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osigu-llms.txt
- group: other
  href: https://artifacts.apis.io/osigu/hosts/osigu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/osigu-hosts.yml
- group: other
  href: https://artifacts.apis.io/osigu/vendors/osigu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/osigu-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.osigu.com/privacy-policy-osigu
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.osigu.com/docs/setup-authentication
- group: docs
  title: ''
  type: Documentation
  url: https://developers.osigu.com/
- group: auth
  href: https://artifacts.apis.io/osigu/security/osigu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osigu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osigu.com
created: '2026-12-18'
description: Osigu provides an AI-powered Revenue Cycle and Claims Management platform that streamlines healthcare payments, offering faster, accurate, and transparent transaction processing across multiple regions. The solution integrates advanced analytics to optimize claim submissions, reduce denials, and improve cash flow for providers and payers alike, supporting both US and Latin American markets.
image: https://cdn.prod.website-files.com/66ffeb1bb0faa7e44a3a31a6/671a5d50982e61523fafae03_Rectangle.png
json_schemas:
- name: ATCProductInteractionDescriptionResource
  property_count: 2
  slug: osigu-atcproduct-interaction-description-resource
- name: ATCProductInteractionsRequest
  property_count: 1
  slug: osigu-atcproduct-interactions-request
- name: ProductInteractionResource
  property_count: 3
  slug: osigu-product-interaction-resource
jsonld:
- class_count: 8
  name: Osigu Context
  property_count: 23
  slug: osigu-context
layout: provider
modified: '2026-12-18'
name: Osigu
nav: Providers
network: true
overview: 'Osigu publishes 10 API contracts, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Account Receivables API, Accounts Receivable API, Arc API, and 13 more. Tagged areas include Company, Healthcare, Artificial Intelligence, Revenue Cycle, and Claims Management.


  The Osigu catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Osigu''s developer surface includes authentication, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 31
rate_limits:
- limit_count: 2
  name: Osigu Rate Limits
  slug: osigu-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Osigu API Rules
  rule_count: 54
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 16
  slug: osigu-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 12.1
      score: 13.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.69
  coverage:
    artifact_dirs: 23
    catalog_earned: 73.8
    catalog_earned_first_party: 8.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 35.6
    contract_quality: 76.6
    developer_ergonomics: 34.3
    discoverability: 78.6
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 16
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Osigu Authentication
  slug: osigu-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Osigu Domain Security
  slug: osigu-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: osigu-register-and-remove-product
  slug: osigu-register-and-remove-product
  url: https://artifacts.apis.io/osigu/skills/osigu-register-and-remove-product.md
slug: osigu
tags:
- Company
- Healthcare
- Artificial Intelligence
- Revenue Cycle
- Claims Management
website: https://osigu.com
---
