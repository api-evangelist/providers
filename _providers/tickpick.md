---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 32.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: TickPick Agentic Access
  operation_count: 17
  slug: tickpick-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.tickpick.com/1.0
  baseurl_source: declared
  description: TickPick's events, venues and performers, so you can map your inventory to TickPick event ids. Read-only.
  name: TickPick Catalog API
  slug: tickpick-catalog-api
- baseURL: https://api.tickpick.com/1.0
  baseurl_source: declared
  description: Create, update, export and delete your listings, or hide them all at once.
  name: TickPick Inventory API
  slug: tickpick-inventory-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/tickpick/agentic-access/tickpick-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tickpick-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tickpick/rules/tickpick-rules.yml
  title: ''
  type: Spectral
  url: rules/tickpick-rules.yml
- group: design
  href: https://artifacts.apis.io/tickpick/json-ld/tickpick-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tickpick-context.jsonld
- group: design
  href: https://artifacts.apis.io/tickpick/vocabulary/tickpick-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tickpick-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tickpick/data-model/tickpick-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tickpick-data-model.yml
- group: design
  href: https://artifacts.apis.io/tickpick/conventions/tickpick-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tickpick-conventions.yml
- group: operate
  href: https://artifacts.apis.io/tickpick/lifecycle/tickpick-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tickpick-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tickpick/lifecycle/tickpick-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tickpick-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tickpick/errors/tickpick-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickpick-error-codes.yml
- group: design
  href: https://artifacts.apis.io/tickpick/errors/tickpick-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tickpick-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tickpick/conformance/tickpick-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tickpick-conformance.yml
- group: other
  href: https://artifacts.apis.io/tickpick/overlays/tickpick-tickpick-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tickpick-tickpick-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/tickpick/llms/tickpick-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tickpick-llms.txt
- group: agent
  href: https://artifacts.apis.io/tickpick/well-known/tickpick-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tickpick-well-known.yml
- group: other
  href: https://artifacts.apis.io/tickpick/hosts/tickpick-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tickpick-hosts.yml
- group: build
  href: https://artifacts.apis.io/tickpick/integrations/tickpick-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tickpick-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tickpick/vendors/tickpick-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tickpick-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.tickpick.com/
- group: auth
  href: https://artifacts.apis.io/tickpick/authentication/tickpick-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tickpick-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.tickpick.com/
- group: auth
  href: https://artifacts.apis.io/tickpick/security/tickpick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tickpick-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.tickpick.com/api/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.tickpick.com/api/
- group: operate
  title: ''
  type: Support
  url: https://support.tickpick.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.tickpick.com/blog/
- group: company
  title: ''
  type: About
  url: https://www.tickpick.com/about/
- group: company
  title: TickPick Large Seller Program (Ticket Brokers)
  type: Partners
  url: https://www.tickpick.com/ticket-brokers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tickpick.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tickpick.com/terms/privacy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tickpick
created: '2026-12-23'
description: 'TickPick (TickPick LLC) is a US live-event ticket marketplace where fans buy and sell tickets to concerts, sports, theater and other events with no service fees: the price shown is the price paid. It backs purchases with a BuyerTrust Guarantee and a BestPrice Guarantee, offers mobile apps, and runs a Large Seller Program for ticket brokers. Its developer portal publishes the TickPick API for brokers, which lists inventory on TickPick and maps it to TickPick events through an event catalog, authenticated with a broker account bearer token.'
image: https://tpblog.tickpick.com/wp-content/uploads/2018/03/tp_top_icon_trans-e1521121298548.png
json_schemas:
- name: BulkInventoryResponse
  property_count: 6
  slug: tickpick-bulk-inventory-response
- name: CatalogEventDto
  property_count: 12
  slug: tickpick-catalog-event-dto
- name: CatalogVenueDto
  property_count: 8
  slug: tickpick-catalog-venue-dto
- name: CreateInventoryRequest
  property_count: 18
  slug: tickpick-create-inventory-request
- name: InventoryDto
  property_count: 21
  slug: tickpick-inventory-dto
- name: PatchInventoryRequest
  property_count: 14
  slug: tickpick-patch-inventory-request
jsonld:
- class_count: 23
  name: Tickpick Context
  property_count: 60
  slug: tickpick-context
layout: provider
modified: '2026-12-25'
name: TickPick
nav: Providers
network: true
overview: 'TickPick publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Catalog API and Inventory API. Tagged areas include Company, Ticketing, Ticket Marketplace, Live Events, and Concerts.


  The TickPick catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TickPick''s developer surface includes documentation, authentication, API reference, support, engineering blog, and 25 more developer resources.'
plans:
- name: TickPick Plans Pricing
  plan_count: 0
  slug: tickpick-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: TickPick Rate Limits
  slug: tickpick-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: TickPick API Rules
  rule_count: 60
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 2
  slug: tickpick-rules
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.4
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 82.6
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TickPick Authentication
  slug: tickpick-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TickPick Domain Security
  slug: tickpick-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tickpick
tags:
- Company
- Ticketing
- Ticket Marketplace
- Live Events
- Concerts
- Sports
- Ticket Brokers
- Inventory
website: https://www.tickpick.com/
---
