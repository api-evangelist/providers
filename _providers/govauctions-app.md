---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 1
apis:
- description: 'Gov Auctions API as documented publicly: 18 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Gov Auctions API
  slug: govauctions-app-api
artifact_total: 11
common:
- group: docs
  title: ''
  type: Documentation
  url: https://govauctions.app/guides
- group: design
  href: https://artifacts.apis.io/govauctions-app/rules/govauctions-app-rules.yml
  title: ''
  type: Spectral
  url: rules/govauctions-app-rules.yml
- group: design
  href: https://artifacts.apis.io/govauctions-app/json-ld/govauctions-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/govauctions-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/govauctions-app/vocabulary/govauctions-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/govauctions-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/govauctions-app/data-model/govauctions-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/govauctions-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/govauctions-app/security/govauctions-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/govauctions-app-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/govauctions-app/conformance/govauctions-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/govauctions-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/govauctions-app/llms/govauctions-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/govauctions-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/govauctions-app/well-known/govauctions-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/govauctions-app-security.txt
- group: agent
  href: https://artifacts.apis.io/govauctions-app/well-known/govauctions-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/govauctions-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/govauctions-app/hosts/govauctions-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/govauctions-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/govauctions-app/vendors/govauctions-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/govauctions-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://govauctions.app/help
- group: company
  title: ''
  type: Newsroom
  url: https://govauctions.app/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://govauctions.app/developers
- group: auth
  href: https://artifacts.apis.io/govauctions-app/security/govauctions-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/govauctions-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/govauctions-app/security/govauctions-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/govauctions-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://govauctions.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://govauctions.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://govauctions.app/terms
created: '2026-11-10'
description: Gov Auctions provides a searchable platform for over 71,000 live government surplus auctions across the United States, aggregating listings from GSA, GovDeals, Public Surplus and more. Users can browse vehicles, electronics, equipment and seized property, view past sale prices, and plan bids without needing to create accounts. The service aims to increase transparency and accessibility of government assets for individuals and businesses.
image: https://govauctions.app/opengraph-image?ba175208d260ad4c
json_schemas:
- name: GetApiV1ListingsResponse
  property_count: 1
  slug: govauctions-app-get-api-v1-listings-response
- name: PostApiV1CompsBatchRequest
  property_count: 1
  slug: govauctions-app-post-api-v1-comps-batch-request
- name: PostApiV1WebhooksRequest
  property_count: 2
  slug: govauctions-app-post-api-v1-webhooks-request
- name: PostApiV1WebhooksResponse
  property_count: 2
  slug: govauctions-app-post-api-v1-webhooks-response
- name: PostCompsBatchRequest
  property_count: 1
  slug: govauctions-app-post-comps-batch-request
- name: PostWebhooksRequest
  property_count: 2
  slug: govauctions-app-post-webhooks-request
jsonld:
- class_count: 6
  name: Govauctions App Context
  property_count: 6
  slug: govauctions-app-context
layout: provider
modified: '2026-11-10'
name: Gov Auctions
nav: Providers
network: true
overview: 'Gov Auctions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Auctions, Government, Surplus, Marketplace, and Search.


  The Gov Auctions catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gov Auctions'' developer surface includes documentation, support, and 18 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Gov Auctions API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: govauctions-app-rules
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.97
      facet: regulatory
      mean: 13.3
      score: 33.1
      weight: 0.15
    base: 25.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.39
  coverage:
    artifact_dirs: 15
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.2
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gov Auctions Domain Security
  slug: govauctions-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Gov Auctions Vulnerability Disclosure
  slug: govauctions-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: govauctions-app
tags:
- Auctions
- Government
- Surplus
- Marketplace
- Search
website: https://govauctions.app/
---
