---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Amtrak''s complete national timetable published as a static General Transit Feed Specification archive, served from content.amtrak.com with no registration, no API key, no click-through licence and no '
  name: Amtrak GTFS Schedule Feed
  slug: amtrak-gtfs-schedule-feed
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/amtrak/packages/amtrak-packages.yml
  title: ''
  type: SDKs
  url: packages/amtrak-packages.yml
- group: build
  href: https://artifacts.apis.io/amtrak/packages/amtrak-packages.yml
  title: ''
  type: Packages
  url: packages/amtrak-packages.yml
- group: other
  href: https://artifacts.apis.io/amtrak/hosts/amtrak-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amtrak-hosts.yml
- group: build
  href: https://artifacts.apis.io/amtrak/integrations/amtrak-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amtrak-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/amtrak/vendors/amtrak-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amtrak-vendors.yml
- group: auth
  href: https://artifacts.apis.io/amtrak/authentication/amtrak-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amtrak-authentication.yml
- group: design
  href: https://artifacts.apis.io/amtrak/conventions/amtrak-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amtrak-conventions.yml
- group: design
  href: https://artifacts.apis.io/amtrak/lifecycle/amtrak-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/amtrak-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/amtrak/conformance/amtrak-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amtrak-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amtrak/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/amtrak/security/amtrak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amtrak-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.amtrak.com/
- group: company
  title: ''
  type: Newsroom
  url: https://media.amtrak.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://media.amtrak.com/rss/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://media.amtrak.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://media.amtrak.com/privacy-policy/
- group: start
  title: ''
  type: TravelAgentPortal
  url: https://portal.railagent.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Amtrak
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amtrak
- group: commercial
  href: https://artifacts.apis.io/amtrak/terms/amtrak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amtrak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amtrak/privacy/amtrak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amtrak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amtrak/eligibility/amtrak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amtrak-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amtrak/ai-preferences/amtrak-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amtrak-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amtrak/data-license/amtrak-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amtrak-data-license.yml
coverage:
  checked: '2026-12-07'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on Amtrak's public website.
  evidence:
  - status: 200
    url: https://www.amtrak.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-28'
description: 'Amtrak (the National Railroad Passenger Corporation) is the federally chartered operator of the United States national intercity passenger rail network, headquartered in Washington, D.C. It runs the Northeast Corridor including Acela, the state-supported corridors, the long-distance network, and the Amtrak Thruway Connecting Service bus network, and its published GTFS feed covers 61 routes, 646 stops, 2,948 trips and 20 operating agencies across the United States and into Canada. In the distribution chain Amtrak sits as a GDS-intermediated supplier of its own inventory: its content reaches third-party booking tools through Travelport Universal API, through Sabre, Apollo and Worldspan on the RailAgent channel, and through rail aggregators including SilverRail, Travelfusion and RailKey Technologies, alongside its own amtrak.com, mobile app and call centre. Its API posture is honestly stated as one open-standard data feed and nothing else. The only machine-readable contract Amtrak
  publishes is a static GTFS schedule archive at content.amtrak.com, which is completely ungated - no key, no registration, no click-through - but which Amtrak advertises nowhere: there is no developer portal, no documentation page, no OpenAPI, no AsyncAPI, no GraphQL, and no published terms of use for the feed. Everything transactional is closed. The developer., docs., data. and partners. subdomains of amtrak.com do not resolve, developers.amtrak.com resolves only to a Microsoft Entra application proxy, api.amtrak.com answers 401 on every path from Akamai NetStorage, and www.amtrak.com returns 403 to every non-browser client, so no first-party terms of service could be retrieved programmatically. A developer who wants shopping, booking, payment, ticketing or servicing does not sign up; they are accredited through Travelport or an aggregator, complete an Amtrak test-case worksheet, pass a three-week UAT, and commit to supporting Amtrak refund fees and eVoucher issuance before production
  credentials are issued.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Amtrak GTFS Schedule Feed record schemas
  property_count: 8
  slug: amtrak-gtfs
layout: provider
modified: '2026-07-28'
name: Amtrak
nav: Providers
network: true
overview: 'Amtrak is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, United States, Rail, Passenger Rail, and Transit.


  Amtrak''s developer surface includes authentication and 23 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 13.3
      score: 18.7
      weight: 0.15
    base: 21.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.06
  coverage:
    artifact_dirs: 26
    catalog_earned: 42.4
    catalog_earned_first_party: 0.0
    catalog_gap: 72.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 4.5
    contract_quality: 8.6
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.1
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amtrak/amtrak-2026-08-07T161348.png
security:
- kind: authentication
  name: Amtrak Authentication
  slug: amtrak-authentication
  summary_line: none · 1 scheme
- kind: domain-security
  name: Amtrak Domain Security
  slug: amtrak-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: amtrak-gtfs-schedule-lookup
  slug: amtrak-gtfs-schedule-lookup
  url: https://artifacts.apis.io/amtrak/skills/amtrak-gtfs-schedule-lookup.md
slug: amtrak
tags:
- Travel
- United States
- Rail
- Passenger Rail
- Transit
- GTFS
- Open Data
- Booking
- Distribution
- GDS
- Corporate Travel
- Travel Agents
- Loyalty
website: https://www.amtrak.com/
---
