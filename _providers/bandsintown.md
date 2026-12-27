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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.5
  scored_at: '2026-12-26'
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
artifact_total: 20
collections:
- collection_type: open
  name: Bandsintown artist events API
  slug: open-bandsintown-artist-events-api
- collection_type: open
  name: Bandsintown artist events artist information API
  slug: open-bandsintown-artist-information-api
common:
- group: agent
  href: https://artifacts.apis.io/bandsintown/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bandsintown/rules/bandsintown-rules.yml
  title: ''
  type: Spectral
  url: rules/bandsintown-rules.yml
- group: design
  href: https://artifacts.apis.io/bandsintown/rules/bandsintown-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bandsintown-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bandsintown/json-ld/bandsintown-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bandsintown-context.jsonld
- group: design
  href: https://artifacts.apis.io/bandsintown/vocabulary/bandsintown-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bandsintown-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/bandsintown/data-model/bandsintown-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bandsintown-data-model.yml
- group: design
  href: https://artifacts.apis.io/bandsintown/conformance/bandsintown-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bandsintown-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bandsintown/llms/bandsintown-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bandsintown-llms.txt
- group: auth
  href: https://artifacts.apis.io/bandsintown/well-known/bandsintown-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bandsintown-help-security.txt
- group: agent
  href: https://artifacts.apis.io/bandsintown/well-known/bandsintown-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bandsintown-well-known.yml
- group: other
  href: https://artifacts.apis.io/bandsintown/hosts/bandsintown-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bandsintown-hosts.yml
- group: build
  href: https://artifacts.apis.io/bandsintown/integrations/bandsintown-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bandsintown-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bandsintown/vendors/bandsintown-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bandsintown-vendors.yml
- group: build
  href: https://artifacts.apis.io/bandsintown/packages/bandsintown-packages.yml
  title: ''
  type: Packages
  url: packages/bandsintown-packages.yml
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
coverage:
  checked: '2026-12-08'
  detail: Documentation pages are JavaScript-rendered and provide no machine‑readable OpenAPI spec.
  evidence:
  - status: 404
    url: https://help.artists.bandsintown.com/openapi.json
  - status: 403
    url: https://rest.bandsintown.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-05-28'
description: Bandsintown is the world’s leading live‑music discovery platform, helping concert‑goers connect with their favorite artists. Through a REST API developers can access artist event listings, venue information, and fan‑notification management. The service powers the largest database of upcoming concert listings and tickets, enabling partners to display tour dates, retrieve artist metadata, filter events by date range, and drive fan engagement via RSVP and notifications. It also offers community features such as fan reviews, concert photos, and exclusive content, fostering a vibrant musical community. API access requires an app_id obtained via the Bandsintown for Artists account settings or a partnership request for broader integration use cases.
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
- name: ArtistData
  property_count: 9
  slug: bandsintown-artist-data
- name: EventData
  property_count: 9
  slug: bandsintown-event-data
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


  The Bandsintown catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Bandsintown''s developer surface includes documentation, getting-started guide, engineering blog, and 30 more developer resources.'
plans:
- name: Bandsintown Plans Pricing
  plan_count: 2
  slug: bandsintown-plans-pricing
random_paper: 31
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
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Bandsintown API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: bandsintown-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 46.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.33
  coverage:
    artifact_dirs: 33
    catalog_earned: 63.2
    catalog_earned_first_party: 0.0
    catalog_gap: 51.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 58.1
    developer_ergonomics: 50.5
    discoverability: 83.9
    operational_transparency: 33.3
  previous_composite: 48.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
