---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 54.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 1
  name: Aisle Agentic Access
  operation_count: 118
  slug: aisle-wedding-agentic-access
  summary_line: 118 operations · 69 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Reusable event dress guidance.
  name: Aisle Dress codes API
  slug: aisle-wedding-dress-codes-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Wedding schedule and invitations.
  name: Aisle Events API
  slug: aisle-wedding-events-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Individual and group invitation codes for custom frontends. Access grants name explicit guests and never change RSVP Parties. All operations require a server-side wedding API key; a guest session toke
  name: Aisle Guest access API
  slug: aisle-wedding-guest-access-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Guestbook notes, song requests, and predictions.
  name: Aisle Guest content API
  slug: aisle-wedding-guest-content-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Manage the wedding guest list and room assignments.
  name: Aisle Guests API
  slug: aisle-wedding-guests-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Wedding-owned uploads, gallery photos, and the site cover.
  name: Aisle Media API
  slug: aisle-wedding-media-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Service discovery and connectivity checks.
  name: Aisle Meta API
  slug: aisle-wedding-meta-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Named households whose members reply together. Codes and guest sessions are managed by your application.
  name: Aisle Parties API
  slug: aisle-wedding-parties-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Create guest checkouts and read the wedding-scoped payment ledger.
  name: Aisle Payments API
  slug: aisle-wedding-payments-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Connect and inspect the couple payout account.
  name: Aisle Payouts API
  slug: aisle-wedding-payouts-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Recommendations and frequently asked questions.
  name: Aisle Recommendations API
  slug: aisle-wedding-recommendations-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Registry items and settled contribution ledger views.
  name: Aisle Registry API
  slug: aisle-wedding-registry-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Read and record guest replies and event invitations.
  name: Aisle RSVP API
  slug: aisle-wedding-rsvp-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Guest-site content and publication.
  name: Aisle Site API
  slug: aisle-wedding-site-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Canonical wedding counts and settled money totals.
  name: Aisle Statistics API
  slug: aisle-wedding-statistics-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Properties, rooms, rates, payment schedules, and stay dates.
  name: Aisle Stays API
  slug: aisle-wedding-stays-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Airports and their transport options.
  name: Aisle Travel API
  slug: aisle-wedding-travel-api
- baseURL: https://api.aisle.wedding/v1
  baseurl_source: declared
  description: Wedding identity and dates.
  name: Aisle Wedding API
  slug: aisle-wedding-wedding-api
artifact_total: 77
common:
- group: other
  href: https://artifacts.apis.io/aisle-wedding/capabilities/aisle-wedding-capability-edges.yml
  title: Aisle Business Capability Map
  type: CapabilityMap
  url: capabilities/aisle-wedding-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/aisle-wedding/agentic-access/aisle-wedding-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/aisle-wedding-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/aisle-wedding/plans/aisle-wedding-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aisle-wedding-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aisle-wedding/rules/aisle-wedding-rules.yml
  title: ''
  type: Spectral
  url: rules/aisle-wedding-rules.yml
- group: design
  href: https://artifacts.apis.io/aisle-wedding/json-ld/aisle-wedding-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aisle-wedding-context.jsonld
- group: design
  href: https://artifacts.apis.io/aisle-wedding/vocabulary/aisle-wedding-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aisle-wedding-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aisle-wedding/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aisle-wedding/data-model/aisle-wedding-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aisle-wedding-data-model.yml
- group: design
  href: https://artifacts.apis.io/aisle-wedding/errors/aisle-wedding-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aisle-wedding-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aisle-wedding/conformance/aisle-wedding-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aisle-wedding-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aisle-wedding/llms/aisle-wedding-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aisle-wedding-llms.txt
- group: agent
  href: https://artifacts.apis.io/aisle-wedding/well-known/aisle-wedding-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aisle-wedding-well-known.yml
- group: other
  href: https://artifacts.apis.io/aisle-wedding/hosts/aisle-wedding-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aisle-wedding-hosts.yml
- group: other
  href: https://artifacts.apis.io/aisle-wedding/vendors/aisle-wedding-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aisle-wedding-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aisle.wedding/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aisle.wedding/privacy
- group: start
  title: ''
  type: Login
  url: https://aisle.wedding/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://aisle.wedding/guides
- group: docs
  title: ''
  type: APIReference
  url: https://api.aisle.wedding/docs
- group: auth
  href: https://artifacts.apis.io/aisle-wedding/authentication/aisle-wedding-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aisle-wedding-authentication.yml
- group: auth
  href: https://artifacts.apis.io/aisle-wedding/security/aisle-wedding-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aisle-wedding-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aisle.wedding/
- group: commercial
  title: ''
  type: Pricing
  url: https://aisle.wedding/pricing
- group: commercial
  href: https://artifacts.apis.io/aisle-wedding/terms/aisle-wedding-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aisle-wedding-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aisle-wedding/privacy/aisle-wedding-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aisle-wedding-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aisle-wedding/eligibility/aisle-wedding-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aisle-wedding-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/aisle-wedding/ai-preferences/aisle-wedding-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/aisle-wedding-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/aisle-wedding/data-license/aisle-wedding-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aisle-wedding-data-license.yml
created: '2026-11-01'
description: Aisle provides a destination wedding venue marketplace and website builder, enabling couples to discover venues worldwide, estimate costs, and manage planning through an integrated platform. Users can browse venues, create wedding websites, collect RSVPs, and handle payments, with features like budgeting tools, checklists, and timeline planning. The service also offers AI assistance via ChatGPT and supports planners with customizable tools and real‑wedding showcases.
image: https://aisle.wedding/og/founders.jpg
json_schemas:
- name: AirportList
  property_count: 3
  slug: aisle-wedding-airport-list
- name: AirportResult
  property_count: 1
  slug: aisle-wedding-airport-result
- name: Checkout
  property_count: 10
  slug: aisle-wedding-checkout
- name: CoverResult
  property_count: 1
  slug: aisle-wedding-cover-result
- name: DeletedResource
  property_count: 1
  slug: aisle-wedding-deleted-resource
- name: DressCode
  property_count: 9
  slug: aisle-wedding-dress-code
- name: Event
  property_count: 22
  slug: aisle-wedding-event
- name: FaqList
  property_count: 3
  slug: aisle-wedding-faq-list
- name: FaqResult
  property_count: 1
  slug: aisle-wedding-faq-result
- name: GuestAccessCreate
  property_count: 3
  slug: aisle-wedding-guest-access-create
- name: GuestAccessIssued
  property_count: 2
  slug: aisle-wedding-guest-access-issued
- name: GuestAccessPatch
  property_count: 3
  slug: aisle-wedding-guest-access-patch
- name: GuestAccess
  property_count: 7
  slug: aisle-wedding-guest-access
- name: GuestAccessSessionIssued
  property_count: 3
  slug: aisle-wedding-guest-access-session-issued
- name: GuestAccessSessionVerify
  property_count: 2
  slug: aisle-wedding-guest-access-session-verify
- name: GuestCreate
  property_count: 13
  slug: aisle-wedding-guest-create
- name: GuestImportRow
  property_count: 9
  slug: aisle-wedding-guest-import-row
- name: GuestInvitation
  property_count: 2
  slug: aisle-wedding-guest-invitation
- name: GuestPatch
  property_count: 24
  slug: aisle-wedding-guest-patch
- name: GuestRsvpInput
  property_count: 5
  slug: aisle-wedding-guest-rsvp-input
- name: GuestRsvp
  property_count: 8
  slug: aisle-wedding-guest-rsvp
- name: Guest
  property_count: 33
  slug: aisle-wedding-guest
- name: GuestbookEntryList
  property_count: 3
  slug: aisle-wedding-guestbook-entry-list
- name: GuestbookEntryResult
  property_count: 1
  slug: aisle-wedding-guestbook-entry-result
- name: Meta
  property_count: 4
  slug: aisle-wedding-meta
- name: PartyCreate
  property_count: 2
  slug: aisle-wedding-party-create
- name: PartyPatch
  property_count: 1
  slug: aisle-wedding-party-patch
- name: Party
  property_count: 6
  slug: aisle-wedding-party
- name: Payment
  property_count: 18
  slug: aisle-wedding-payment
- name: PayoutLink
  property_count: 2
  slug: aisle-wedding-payout-link
- name: PayoutStatus
  property_count: 5
  slug: aisle-wedding-payout-status
- name: PhotoList
  property_count: 3
  slug: aisle-wedding-photo-list
- name: PhotoRegistrationResult
  property_count: 1
  slug: aisle-wedding-photo-registration-result
- name: PredictionList
  property_count: 3
  slug: aisle-wedding-prediction-list
- name: PredictionResponseList
  property_count: 3
  slug: aisle-wedding-prediction-response-list
- name: PredictionResponseResult
  property_count: 1
  slug: aisle-wedding-prediction-response-result
- name: PropertyList
  property_count: 3
  slug: aisle-wedding-property-list
- name: PropertyResult
  property_count: 1
  slug: aisle-wedding-property-result
- name: PublicUploadInstructions
  property_count: 2
  slug: aisle-wedding-public-upload-instructions
- name: RecommendationList
  property_count: 3
  slug: aisle-wedding-recommendation-list
- name: RecommendationResult
  property_count: 1
  slug: aisle-wedding-recommendation-result
- name: RegistryContributionList
  property_count: 3
  slug: aisle-wedding-registry-contribution-list
- name: RegistryItemList
  property_count: 3
  slug: aisle-wedding-registry-item-list
- name: RegistryItemResult
  property_count: 1
  slug: aisle-wedding-registry-item-result
- name: RegistrySummaryResult
  property_count: 1
  slug: aisle-wedding-registry-summary-result
- name: RoomList
  property_count: 3
  slug: aisle-wedding-room-list
- name: RoomResult
  property_count: 1
  slug: aisle-wedding-room-result
- name: SongRequestList
  property_count: 3
  slug: aisle-wedding-song-request-list
- name: TransportOptionList
  property_count: 3
  slug: aisle-wedding-transport-option-list
- name: TransportOptionResult
  property_count: 1
  slug: aisle-wedding-transport-option-result
- name: Wedding
  property_count: 18
  slug: aisle-wedding-wedding
- name: WeddingStatsResult
  property_count: 1
  slug: aisle-wedding-wedding-stats-result
jsonld:
- class_count: 111
  name: Aisle Wedding Context
  property_count: 289
  slug: aisle-wedding-context
layout: provider
modified: '2026-11-01'
name: Aisle
nav: Providers
network: true
overview: 'Aisle publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Dress codes API, Events API, Guest access API, and 15 more. Tagged areas include Wedding, Planning, Software-as-a-Service, and Marketplace.


  The Aisle catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aisle''s developer surface includes documentation, API reference, authentication, pricing, and 24 more developer resources.'
plans:
- name: Aisle Plans Pricing
  plan_count: 2
  slug: aisle-wedding-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: Aisle API Rules
  rule_count: 15
  severity_counts:
    error: 11
    hint: 0
    info: 2
    warn: 2
  slug: aisle-wedding-rules
score:
  band: developing
  composite: 51.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 48.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.36
  coverage:
    artifact_dirs: 27
    catalog_earned: 65.8
    catalog_earned_first_party: 8.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 77.6
    developer_ergonomics: 29.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/aisle-wedding/aisle-wedding-2026-12-08T092426.png
security:
- kind: authentication
  name: Aisle Authentication
  slug: aisle-wedding-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Aisle Domain Security
  slug: aisle-wedding-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: aisle-wedding-create-guest-assign-room
  slug: aisle-wedding-create-guest-assign-room
  url: https://artifacts.apis.io/aisle-wedding/skills/aisle-wedding-create-guest-assign-room.md
slug: aisle-wedding
tags:
- Wedding
- Planning
- Software-as-a-Service
- Marketplace
website: https://aisle.wedding/
---
