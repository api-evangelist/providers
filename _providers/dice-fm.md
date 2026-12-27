---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.1
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Query a partner's events through the DICE Ticket Holders GraphQL API - event name, state, start/end datetimes, currency, URL, artists, genres, ticket types, price tiers, and total ticket allocation. E
  name: DICE Events API
  slug: dice-fm-events-api
- description: Retrieve who currently holds a ticket for an event for access management and attendance tracking - ticket code, ticket type, seat, full price, fees, commission and DICE commission, the holder (fan), c
  name: DICE Tickets and Ticket Holders API
  slug: dice-fm-tickets-api
- description: 'Query orders and sales to understand event finances and feed sales into business intelligence - purchase timestamp, quantity, sales channel, full price, commission and DICE commission, fee breakdown, '
  name: DICE Orders and Sales API
  slug: dice-fm-orders-sales-api
- description: Track ticket returns and transfers - a Return links a ticket and order with a returned-at timestamp and reason, and a TicketTransfer records tickets and orders moved between fans with a transferred-at
  name: DICE Returns and Transfers API
  slug: dice-fm-returns-transfers-api
- description: Read venue details attached to events - venue name, type, age limit, address fields, coordinates, and timezone. Venues are resolved through the events they host on the Ticket Holders GraphQL schema. E
  name: DICE Venues API
  slug: dice-fm-venues-api
- baseURL: https://link.dice.fm
  baseurl_source: declared
  description: DICE API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: DICE API
  slug: dice-fm-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/dice-fm/rules/dice-fm-rules.yml
  title: ''
  type: Spectral
  url: rules/dice-fm-rules.yml
- group: design
  href: https://artifacts.apis.io/dice-fm/json-ld/dice-fm-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/dice-fm-context.jsonld
- group: design
  href: https://artifacts.apis.io/dice-fm/vocabulary/dice-fm-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dice-fm-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/dice-fm/data-model/dice-fm-data-model.yml
  title: ''
  type: DataModel
  url: data-model/dice-fm-data-model.yml
- group: auth
  href: https://artifacts.apis.io/dice-fm/security/dice-fm-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/dice-fm-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/dice-fm/conformance/dice-fm-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dice-fm-conformance.yml
- group: auth
  href: https://artifacts.apis.io/dice-fm/well-known/dice-fm-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dice-fm-security.txt
- group: auth
  href: https://artifacts.apis.io/dice-fm/well-known/dice-fm-partners-endpoint-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dice-fm-partners-endpoint-security.txt
- group: auth
  href: https://artifacts.apis.io/dice-fm/well-known/dice-fm-mio-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dice-fm-mio-security.txt
- group: auth
  href: https://artifacts.apis.io/dice-fm/well-known/dice-fm-link-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dice-fm-link-security.txt
- group: auth
  href: https://artifacts.apis.io/dice-fm/well-known/dice-fm-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dice-fm-api-security.txt
- group: agent
  href: https://artifacts.apis.io/dice-fm/well-known/dice-fm-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dice-fm-well-known.yml
- group: other
  href: https://artifacts.apis.io/dice-fm/hosts/dice-fm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dice-fm-hosts.yml
- group: other
  href: https://artifacts.apis.io/dice-fm/vendors/dice-fm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dice-fm-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dice.fm/terms_and_conditions.html
- group: operate
  title: ''
  type: Support
  url: https://support.dice.fm/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dice.fm/privacy_policy.html
- group: company
  title: ''
  type: Newsroom
  url: https://dice.fm/press
- group: auth
  href: https://artifacts.apis.io/dice-fm/security/dice-fm-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dice-fm-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dice-fm/security/dice-fm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dice-fm-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dicefm
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dice-fm
- group: company
  title: ''
  type: Website
  url: https://dice.fm
- group: docs
  title: ''
  type: Documentation
  url: https://partners-endpoint.dice.fm/graphql/docs/index.html
- group: start
  title: ''
  type: Portal
  url: https://mio.dice.fm/
- group: start
  title: ''
  type: SignUp
  url: https://dice.fm/partners
- group: commercial
  href: https://artifacts.apis.io/dice-fm/plans/dice-fm-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dice-fm-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dice-fm/rate-limits/dice-fm-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dice-fm-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dice-fm/finops/dice-fm-finops.yml
  title: ''
  type: FinOps
  url: finops/dice-fm-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://dice.fm/blog
coverage:
  checked: '2026-12-08'
  detail: GraphQL endpoint requires authentication token, returning 401/403, preventing contract retrieval.
  evidence:
  - status: 401
    url: https://partners-endpoint.dice.fm/graphql
  - status: 403
    url: https://api.dice.fm/mcp
  reason: auth-required
  state: gated
created: '2026-07-05'
description: DICE is a live‑music and events ticketing platform that enables fans to discover, purchase, and attend concerts, festivals, club nights, and other live experiences through its mobile app and website. The company also provides a partner platform, MIO, which allows promoters, venues, and festivals to manage events, tickets, sales, and related data. Through a gated GraphQL Ticket Holders API, partners can query event details, ticket inventories, ticket holder information, orders, returns, and transfers, with access secured via API tokens issued in MIO. This description reflects the publicly available information from the DICE website without referencing internal counts.
finops:
- has_sources: true
  method: generated
  name: DICE Finops
  primary_unit: ''
  service_category: Ticketing and Events
  slug: dice-fm-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dice-fm.png
json_schemas:
- name: PostAe6Xpxpd7JbResponse
  property_count: 1
  slug: dice-fm-post-ae6-xpxpd7-jb-response
- name: PostGraphqlRequest
  property_count: 1
  slug: dice-fm-post-graphql-request
- name: PostGraphqlResponse
  property_count: 2
  slug: dice-fm-post-graphql-response
jsonld:
- class_count: 3
  name: Dice Fm Context
  property_count: 4
  slug: dice-fm-context
layout: provider
modified: '2026-07-05'
name: DICE
nav: Providers
network: true
overview: 'DICE is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Ticketing, Live Music, Event, GraphQL, and Entertainment.


  The DICE catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  DICE''s developer surface includes support, documentation, developer portal, signup flow, engineering blog, and 25 more developer resources.'
plans:
- name: DICE Plans Pricing
  plan_count: 2
  slug: dice-fm-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: DICE Rate Limits
  slug: dice-fm-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: DICE API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: dice-fm-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 32.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.07
  coverage:
    artifact_dirs: 22
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 21.4
  previous_composite: 34.1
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
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dice-fm/dice-fm-2026-07-25T211936.png
security:
- kind: domain-security
  name: DICE Domain Security
  slug: dice-fm-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DICE Vulnerability Disclosure
  slug: dice-fm-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dice-fm
tags:
- Ticketing
- Live Music
- Event
- GraphQL
- Entertainment
- Partner API
website: https://dice.fm
---
