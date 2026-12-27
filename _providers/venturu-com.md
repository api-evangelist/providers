---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Venturu Agentic Access
  operation_count: 5
  slug: venturu-com-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.venturu.com/api
  baseurl_source: declared
  description: The Partner API from Venturu, for partner.
  name: Venturu Partner API
  slug: venturu-com-partner-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/venturu-com/agentic-access/venturu-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/venturu-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/venturu-com/rules/venturu-com-rules.yml
  title: ''
  type: Spectral
  url: rules/venturu-com-rules.yml
- group: design
  href: https://artifacts.apis.io/venturu-com/json-ld/venturu-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/venturu-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/venturu-com/vocabulary/venturu-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/venturu-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/venturu-com/data-model/venturu-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/venturu-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/venturu-com/authentication/venturu-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/venturu-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/venturu-com/errors/venturu-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/venturu-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/venturu-com/conformance/venturu-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/venturu-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/venturu-com/llms/venturu-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/venturu-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/venturu-com/llms/venturi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/venturi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/venturu-com/a2a/venturu-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/venturu-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/venturu-com/well-known/venturu-com-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/venturu-com-support-security.txt
- group: agent
  href: https://artifacts.apis.io/venturu-com/well-known/venturu-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/venturu-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/venturu-com/hosts/venturu-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/venturu-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/venturu-com/vendors/venturu-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/venturu-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.venturu.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.venturu.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Venturu
- group: auth
  href: https://artifacts.apis.io/venturu-com/security/venturu-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/venturu-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://venturu.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.venturu.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.venturu.com/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://developers.venturu.com/api-reference/partner/get-health
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.venturu.com/getting-started/authentication
- group: operate
  title: ''
  type: Support
  url: https://support.venturu.com
- group: company
  title: ''
  type: Blog
  url: https://www.venturu.com/blog
created: '2026-11-27'
description: Venturu is a free online marketplace that connects buyers and sellers of local businesses worldwide. Launched in early 2025, it offers verified listings, licensed brokers, and tools for valuation and acquisition, aiming to simplify the process of buying and selling small enterprises across the United States and internationally.
image: https://www.venturu.com/brand/covers/venturu-social.png
json_schemas:
- name: getLeadsForOfficeResponseSchema
  property_count: 4
  slug: venturu-com-get-leads-for-office-response-schema
- name: getLeadsForOrganizationResponseSchema
  property_count: 5
  slug: venturu-com-get-leads-for-organization-response-schema
- name: putBrokerRequestSchema
  property_count: 8
  slug: venturu-com-put-broker-request-schema
- name: putBrokerResponseSchema
  property_count: 4
  slug: venturu-com-put-broker-response-schema
- name: putListingRequestSchema
  property_count: 13
  slug: venturu-com-put-listing-request-schema
- name: putListingResponseSchema
  property_count: 4
  slug: venturu-com-put-listing-response-schema
jsonld:
- class_count: 21
  name: Venturu Com Context
  property_count: 39
  slug: venturu-com-context
layout: provider
modified: '2026-11-27'
name: Venturu
nav: Providers
network: true
overview: 'Venturu publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Partner API. Tagged areas include Company, Marketplace, Business, Brokerage, and Real Estate.


  The Venturu catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Venturu''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 20 more developer resources.'
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Venturu API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: venturu-com-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 20.6
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 44.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.81
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.9
    developer_ergonomics: 55.8
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
security:
- kind: authentication
  name: Venturu Authentication
  slug: venturu-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Venturu Domain Security
  slug: venturu-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: venturu-com
tags:
- Company
- Marketplace
- Business
- Brokerage
- Real Estate
website: https://venturu.com/
---
