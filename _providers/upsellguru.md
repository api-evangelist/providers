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
  band: agent-aware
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
    pagination_ratio: false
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
  score: 26.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: UpsellGuru Agentic Access
  operation_count: 24
  slug: upsellguru-agentic-access
  summary_line: 24 operations · 14 acting
api_count: 1
apis:
- baseURL: https://api.upsellguru.com
  baseurl_source: declared
  description: Room Type availability
  name: UpsellGuru Availability API
  slug: upsellguru-availability-api
- baseURL: https://api.upsellguru.com
  baseurl_source: declared
  description: Booked Extras purchased on UpsellGuru
  name: UpsellGuru Booked Extras API
  slug: upsellguru-bookedextras-api
- baseURL: https://api.upsellguru.com
  baseurl_source: declared
  description: Extra Types configured in UpsellGuru
  name: UpsellGuru Extra Types API
  slug: upsellguru-extratypes-api
- baseURL: https://api.upsellguru.com
  baseurl_source: declared
  description: Hotels configured in UpsellGuru
  name: UpsellGuru Hotels API
  slug: upsellguru-hotels-api
- baseURL: https://api.upsellguru.com
  baseurl_source: declared
  description: Reservations stored in UpsellGuru
  name: UpsellGuru Reservations API
  slug: upsellguru-reservations-api
- baseURL: https://api.upsellguru.com
  baseurl_source: declared
  description: Room Types configured in UpsellGuru
  name: UpsellGuru Room Types API
  slug: upsellguru-roomtypes-api
- baseURL: https://api.upsellguru.com
  baseurl_source: declared
  description: Confirmed Room Upgrades sold on UpsellGuru
  name: UpsellGuru Room Upgrades API
  slug: upsellguru-roomupgrades-api
- baseURL: https://api.upsellguru.com
  baseurl_source: declared
  description: Upgrade Bids placed on UpsellGuru
  name: UpsellGuru Upgrade Bids API
  slug: upsellguru-upgradebids-api
- baseURL: https://api.upsellguru.com
  baseurl_source: declared
  description: users with access to UpsellGuru Extranet
  name: UpsellGuru Users API
  slug: upsellguru-users-api
artifact_total: 26
common:
- group: other
  href: https://artifacts.apis.io/upsellguru/capabilities/upsellguru-capability-edges.yml
  title: UpsellGuru Business Capability Map
  type: CapabilityMap
  url: capabilities/upsellguru-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/upsellguru/agentic-access/upsellguru-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/upsellguru-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/upsellguru/plans/upsellguru-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/upsellguru-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/upsellguru/rules/upsellguru-rules.yml
  title: ''
  type: Spectral
  url: rules/upsellguru-rules.yml
- group: design
  href: https://artifacts.apis.io/upsellguru/json-ld/upsellguru-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/upsellguru-context.jsonld
- group: design
  href: https://artifacts.apis.io/upsellguru/vocabulary/upsellguru-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/upsellguru-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/upsellguru/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/upsellguru/data-model/upsellguru-data-model.yml
  title: ''
  type: DataModel
  url: data-model/upsellguru-data-model.yml
- group: design
  href: https://artifacts.apis.io/upsellguru/errors/upsellguru-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/upsellguru-problem-types.yml
- group: design
  href: https://artifacts.apis.io/upsellguru/conformance/upsellguru-conformance.yml
  title: ''
  type: Conformance
  url: conformance/upsellguru-conformance.yml
- group: other
  href: https://artifacts.apis.io/upsellguru/hosts/upsellguru-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upsellguru-hosts.yml
- group: other
  href: https://artifacts.apis.io/upsellguru/vendors/upsellguru-vendors.yml
  title: ''
  type: Vendors
  url: vendors/upsellguru-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.upsellguru.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upsellguru
- group: auth
  href: https://artifacts.apis.io/upsellguru/authentication/upsellguru-authentication.yml
  title: ''
  type: Authentication
  url: authentication/upsellguru-authentication.yml
- group: auth
  href: https://artifacts.apis.io/upsellguru/security/upsellguru-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upsellguru-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upsellguru.com/
- group: operate
  title: ''
  type: Support
  url: https://upsellguru.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://upsellguru.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://upsellguru.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://upsellguru.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://upsellguru.com/privacy-policy/
created: '2026-11-16'
description: UpsellGuru provides hotel upsell software and a hospitality dashboard that helps hotels increase revenue through pre-arrival, on-arrival, and in-stay upselling solutions. Their platform offers features such as personalized offers, integration with property management systems, and professional services to optimize guest spending while enhancing satisfaction. Over 1,000 hotels use UpsellGuru to boost profits and improve guest experiences.
image: https://upsellguru.com/wp-content/uploads/2024/11/couple-in-a-hotel.webp
json_schemas:
- name: BasicExtraType
  property_count: 35
  slug: upsellguru-basic-extra-type
- name: BasicReservation
  property_count: 17
  slug: upsellguru-basic-reservation
- name: BasicRoomType
  property_count: 9
  slug: upsellguru-basic-room-type
- name: SaveBookedExtraRequest
  property_count: 9
  slug: upsellguru-save-booked-extra-request
- name: SaveUpgradeBidRequest
  property_count: 7
  slug: upsellguru-save-upgrade-bid-request
- name: UpgradeBid
  property_count: 11
  slug: upsellguru-upgrade-bid
jsonld:
- class_count: 50
  name: Upsellguru Context
  property_count: 111
  slug: upsellguru-context
layout: provider
modified: '2026-11-16'
name: UpsellGuru
nav: Providers
network: true
overview: 'UpsellGuru publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Availability API, Booked Extras API, Extra Types API, and 6 more. Tagged areas include Company, Hospitality, Software-as-a-Service, Revenue, and Upselling.


  The UpsellGuru catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UpsellGuru''s developer surface includes documentation, authentication, support, engineering blog, pricing, and 17 more developer resources.'
plans:
- name: UpsellGuru Plans Pricing
  plan_count: 3
  slug: upsellguru-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: UpsellGuru API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: upsellguru-rules
score:
  band: thin
  composite: 39.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.19
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 26.2
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 39.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: UpsellGuru Authentication
  slug: upsellguru-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: UpsellGuru Domain Security
  slug: upsellguru-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 5
skills:
- name: upsellguru-booked-extras-create
  slug: upsellguru-booked-extras-create
  url: https://artifacts.apis.io/upsellguru/skills/upsellguru-booked-extras-create.md
- name: upsellguru-create-user-and-generate-token
  slug: upsellguru-create-user-and-generate-token
  url: https://artifacts.apis.io/upsellguru/skills/upsellguru-create-user-and-generate-token.md
- name: upsellguru-roomtype-create-and-list
  slug: upsellguru-roomtype-create-and-list
  url: https://artifacts.apis.io/upsellguru/skills/upsellguru-roomtype-create-and-list.md
- name: upsellguru-save-and-upsell-reservation
  slug: upsellguru-save-and-upsell-reservation
  url: https://artifacts.apis.io/upsellguru/skills/upsellguru-save-and-upsell-reservation.md
- name: upsellguru-upgrade-bids-workflow
  slug: upsellguru-upgrade-bids-workflow
  url: https://artifacts.apis.io/upsellguru/skills/upsellguru-upgrade-bids-workflow.md
slug: upsellguru
tags:
- Company
- Hospitality
- Software-as-a-Service
- Revenue
- Upselling
website: https://upsellguru.com/
---
