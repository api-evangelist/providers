---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.1
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Bandsintown Agentic Access
  operation_count: 2
  slug: bandsintown-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://rest.bandsintown.com
  baseurl_source: declared
  description: The artist events API from Bandsintown — 1 operation(s) for artist events.
  name: Bandsintown artist events API
  slug: bandsintown-artist-events-api
- baseURL: https://rest.bandsintown.com
  baseurl_source: declared
  description: The artist information API from Bandsintown — 1 operation(s) for artist information.
  name: Bandsintown artist information API
  slug: bandsintown-artist-information-api
artifact_total: 17
collections:
- collection_type: open
  name: Bandsintown artist events API
  slug: open-bandsintown-artist-events-api
- collection_type: open
  name: Bandsintown artist events artist information API
  slug: open-bandsintown-artist-information-api
common:
- group: agent
  href: https://artifacts.apis.io/bandsintown/agentic-access/bandsintown-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bandsintown-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bandsintown/security/bandsintown-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bandsintown-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bandsintown.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.artists.bandsintown.com/en/articles/9186477-api-documentation
- group: start
  title: ''
  type: GettingStarted
  url: https://help.artists.bandsintown.com/en/articles/7053475-what-is-the-bandsintown-api
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bandsintown
- group: build
  title: ''
  type: SDKs
  url: https://github.com/bandsintown/api-gem
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bandsintown.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corp.bandsintown.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corp.bandsintown.com/privacy
- group: operate
  title: ''
  type: Contact
  url: mailto:API@bandsintown.com
- group: company
  title: ''
  type: Blog
  url: https://artists.bandsintown.com/blog
- group: commercial
  href: https://artifacts.apis.io/bandsintown/plans/bandsintown-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bandsintown-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bandsintown/rate-limits/bandsintown-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bandsintown-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bandsintown/finops/bandsintown-finops.yml
  title: ''
  type: FinOps
  url: finops/bandsintown-finops.yml
- group: commercial
  href: https://artifacts.apis.io/bandsintown/terms/bandsintown-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bandsintown-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bandsintown/privacy/bandsintown-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bandsintown-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bandsintown/eligibility/bandsintown-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bandsintown-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bandsintown/data-license/bandsintown-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bandsintown-data-license.yml
created: '2026-05-28'
description: Bandsintown is a concert discovery platform that connects fans with live music events through a REST API for accessing artist event listings, venue information, and fan notification management. The platform serves as the largest database of upcoming concert listings and concert tickets, enabling artists, developers, and partners to display tour dates, retrieve artist metadata, filter events by date range, and drive fan engagement through RSVP and notification tracking. API access requires an app_id parameter obtained through the Bandsintown for Artists account settings or via a partnership request for broader integration use cases.
examples:
- key_count: 9
  name: Artist Data Example
  slug: artist-data-example
- key_count: 9
  name: Event Data Example
  slug: event-data-example
finops:
- has_sources: true
  method: generated
  name: Bandsintown Finops
  primary_unit: ''
  service_category: ''
  slug: bandsintown-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bandsintown.png
json_schemas:
- name: ArtistData
  property_count: 9
  slug: artist-data
- name: EventData
  property_count: 9
  slug: event-data
- name: OfferData
  property_count: 3
  slug: offer-data
- name: VenueData
  property_count: 6
  slug: venue-data
jsonld:
- class_count: 8
  name: Bandsintown Context
  property_count: 19
  slug: bandsintown-context
layout: provider
modified: '2026-06-13'
name: Bandsintown
nav: Providers
network: true
overview: 'Bandsintown publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: artist events API and artist information API. Tagged areas include Concerts, Live Music, Event, Artists, and Venues.


  The Bandsintown catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Bandsintown''s developer surface includes documentation, getting-started guide, engineering blog, and 16 more developer resources.'
plans:
- name: Bandsintown Plans Pricing
  plan_count: 2
  slug: bandsintown-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Bandsintown Rate Limits
  slug: bandsintown-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Bandsintown — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: bandsintown-jsonschema-spectral-rules
score:
  band: developing
  composite: 39.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 39.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.77
  coverage:
    artifact_dirs: 22
    catalog_earned: 55.3
    catalog_earned_first_party: 0.0
    catalog_gap: 59.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 9.8
    contract_quality: 50.1
    developer_ergonomics: 45.2
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 39.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/bandsintown/bandsintown-2026-06-20T172944.png
security:
- kind: domain-security
  name: Bandsintown Domain Security
  slug: bandsintown-domain-security
  summary_line: TLSv1.3 · DMARC
slug: bandsintown
tags:
- Concerts
- Live Music
- Event
- Artists
- Venues
- Music Discovery
- tour dates
- Ticketing
- fan notifications
- Entertainment
website: https://www.bandsintown.com/
---
