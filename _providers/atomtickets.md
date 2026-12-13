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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-12'
api_count: 3
apis:
- baseURL: https://developers.atomtickets.com/api
  baseurl_source: declared
  description: Partner API for managing venues, productions, showtimes, ordering and loyalty.
  name: Atomtickets Partner API
  slug: atomtickets-partner-api
- baseURL: https://developers.atomtickets.com/api
  baseurl_source: declared
  description: The Partner API from Atomtickets — 12 operation(s) for partner.
  name: Atomtickets Partner API
  slug: atomtickets-partner-api
- baseURL: https://developers.atomtickets.com/api
  baseurl_source: declared
  description: The Ping API from Atomtickets — 1 operation(s) for ping.
  name: Atomtickets Ping API
  slug: atomtickets-ping-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/atomtickets/rules/atomtickets-rules.yml
  title: ''
  type: Spectral
  url: rules/atomtickets-rules.yml
- group: design
  href: https://artifacts.apis.io/atomtickets/json-ld/atomtickets-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/atomtickets-context.jsonld
- group: design
  href: https://artifacts.apis.io/atomtickets/vocabulary/atomtickets-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/atomtickets-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/atomtickets/data-model/atomtickets-data-model.yml
  title: ''
  type: DataModel
  url: data-model/atomtickets-data-model.yml
- group: design
  href: https://artifacts.apis.io/atomtickets/conformance/atomtickets-conformance.yml
  title: ''
  type: Conformance
  url: conformance/atomtickets-conformance.yml
- group: other
  href: https://artifacts.apis.io/atomtickets/hosts/atomtickets-hosts.yml
  title: ''
  type: Hosts
  url: hosts/atomtickets-hosts.yml
- group: other
  href: https://artifacts.apis.io/atomtickets/vendors/atomtickets-vendors.yml
  title: ''
  type: Vendors
  url: vendors/atomtickets-vendors.yml
- group: build
  href: https://artifacts.apis.io/atomtickets/packages/atomtickets-packages.yml
  title: ''
  type: SDKs
  url: packages/atomtickets-packages.yml
- group: build
  href: https://artifacts.apis.io/atomtickets/packages/atomtickets-packages.yml
  title: ''
  type: Packages
  url: packages/atomtickets-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.atomtickets.com/tos
- group: operate
  title: ''
  type: Support
  url: https://www.atomtickets.com/help/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.atomtickets.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.atomtickets.com/press
- group: start
  title: ''
  type: Login
  url: https://www.atomtickets.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.atomtickets.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.atomtickets.com/getting-started/introduction/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.atomtickets.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AtomTickets
- group: auth
  href: https://artifacts.apis.io/atomtickets/security/atomtickets-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/atomtickets-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.atomtickets.com
- group: commercial
  href: https://artifacts.apis.io/atomtickets/terms/atomtickets-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/atomtickets-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/atomtickets/privacy/atomtickets-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/atomtickets-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/atomtickets/eligibility/atomtickets-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/atomtickets-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/atomtickets/ai-preferences/atomtickets-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/atomtickets-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/atomtickets/data-license/atomtickets-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/atomtickets-data-license.yml
coverage:
  checked: 2026-09-26
  detail: Developer portal provides HTML docs but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://developers.atomtickets.com/api/venues/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Atomtickets is a ticketing platform that provides APIs for event organizers to create, manage, and sell tickets online. It offers functionalities such as event creation, seat selection, pricing tiers, discount codes, and real-time sales analytics. The service aims to simplify ticket distribution for concerts, conferences, and other live events, integrating with payment gateways and offering webhook notifications for transaction updates. Atomtickets targets both small venues and large enterprises, emphasizing scalability, security, and a developer-friendly experience.
image: https://images.atomtickets.com/image/upload/website/share-site.png
json_schemas:
- name: GetPartnerV1ProductionSearchBynameResponse
  property_count: 12
  slug: atomtickets-get-partner-v1-production-search-byname-response
- name: GetPartnerV1ProductionsByvendorproductionidByvendorproductio
  property_count: 11
  slug: atomtickets-get-partner-v1-productions-byvendorproductionid-byvendorproductio
- name: GetPartnerV1VenueDetailsDetailidResponse
  property_count: 2
  slug: atomtickets-get-partner-v1-venue-details-detailid-response
- name: GetPartnerV1VenuesByvendorvenueidByvendorvenueididShowtimesB
  property_count: 3
  slug: atomtickets-get-partner-v1-venues-byvendorvenueid-byvendorvenueidid-showtimes-b
- name: GetPartnerV1VenuesC00682352378ShowtimesByvendorshowtimeidByv
  property_count: 3
  slug: atomtickets-get-partner-v1-venues-c00682352378-showtimes-byvendorshowtimeid-byv
- name: PostPartnerV1V1IdDetailsByidsResponse
  property_count: 13
  slug: atomtickets-post-partner-v1-v1-id-details-byids-response
jsonld:
- class_count: 15
  name: Atomtickets Context
  property_count: 33
  slug: atomtickets-context
layout: provider
modified: '2026-09-26'
name: Atomtickets
nav: Providers
network: true
overview: 'Atomtickets is listed with 3 APIs on the [APIs.io](https://apis.io/) network, including Partner API, Ping API, and 1 more. Tagged areas include Company, Ticketing, Event, and Payments.


  The Atomtickets catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Atomtickets'' developer surface includes support, getting-started guide, documentation, and 22 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Atomtickets API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: atomtickets-rules
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 19.5
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.88
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -4.4
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 29.5
    developer_ergonomics: 20.9
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 32.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.6
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/atomtickets/atomtickets-2026-10-11T100756.png
security:
- kind: domain-security
  name: Atomtickets Domain Security
  slug: atomtickets-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: atomtickets
tags:
- Company
- Ticketing
- Event
- Payments
website: https://www.atomtickets.com
---
