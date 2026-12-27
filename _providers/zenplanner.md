---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 21.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Zen Planner Agentic Access
  operation_count: 10
  slug: zenplanner-agentic-access
  summary_line: 10 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.partners.daxko.com/api/v1
  baseurl_source: declared
  description: The Classes API from Zen Planner — 3 operation(s) for classes.
  name: Zen Planner Classes API
  slug: zenplanner-classes-api
- baseURL: https://api.partners.daxko.com/api/v1
  baseurl_source: declared
  description: The Groups API from Zen Planner — 1 operation(s) for groups.
  name: Zen Planner Groups API
  slug: zenplanner-groups-api
- baseURL: https://api.partners.daxko.com/api/v1
  baseurl_source: declared
  description: The Locations API from Zen Planner — 1 operation(s) for locations.
  name: Zen Planner Locations API
  slug: zenplanner-locations-api
- baseURL: https://api.partners.daxko.com/api/v1
  baseurl_source: declared
  description: The Memberships API from Zen Planner — 1 operation(s) for memberships.
  name: Zen Planner Memberships API
  slug: zenplanner-memberships-api
- baseURL: https://api.partners.daxko.com/api/v1
  baseurl_source: declared
  description: The People API from Zen Planner — 2 operation(s) for people.
  name: Zen Planner People API
  slug: zenplanner-people-api
- baseURL: https://api.partners.daxko.com/api/v1
  baseurl_source: declared
  description: The Programs API from Zen Planner — 1 operation(s) for programs.
  name: Zen Planner Programs API
  slug: zenplanner-programs-api
- baseURL: https://api.partners.daxko.com/api/v1
  baseurl_source: declared
  description: The Prospects API from Zen Planner — 1 operation(s) for prospects.
  name: Zen Planner Prospects API
  slug: zenplanner-prospects-api
artifact_total: 20
collections:
- collection_type: open
  name: Zen Planner Classes API
  slug: open-zenplanner-classes-api
- collection_type: open
  name: Zen Planner Classes Groups API
  slug: open-zenplanner-groups-api
- collection_type: open
  name: Zen Planner Classes Locations API
  slug: open-zenplanner-locations-api
- collection_type: open
  name: Zen Planner Classes Memberships API
  slug: open-zenplanner-memberships-api
- collection_type: open
  name: Zen Planner Classes People API
  slug: open-zenplanner-people-api
- collection_type: open
  name: Zen Planner Classes Programs API
  slug: open-zenplanner-programs-api
- collection_type: open
  name: Zen Planner Classes Prospects API
  slug: open-zenplanner-prospects-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.zenplanner.com/feed
- group: other
  href: https://artifacts.apis.io/zenplanner/capabilities/zenplanner-capability-edges.yml
  title: Zen Planner Business Capability Map
  type: CapabilityMap
  url: capabilities/zenplanner-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zenplanner/agentic-access/zenplanner-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zenplanner-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zenplanner/security/zenplanner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenplanner-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zenplanner/authentication/zenplanner-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenplanner-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zenplanner/scopes/zenplanner-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zenplanner-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zenplanner
- group: company
  title: ''
  type: Website
  url: https://zenplanner.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.partners.daxko.com/openapi/ZenPlanner/v1/
- group: commercial
  href: https://artifacts.apis.io/zenplanner/plans/zenplanner-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zenplanner-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://zenplanner.com/feed/
created: '2026-07-04'
description: Zen Planner is gym, martial arts, yoga, affiliate, and fitness studio management software covering membership management, billing and payments, class scheduling, attendance and check-ins, skills and belt tracking, and a member app. Zen Planner is owned by Daxko, and its developer API is published on the shared Daxko Partners platform as the Zen Planner API. The API is partner-gated - access is requested through a Daxko sales representative - but the API reference is publicly documented via Daxko's Redocly-hosted docs. It exposes REST endpoints for People, Memberships, Classes (schedules, reservations, attendances), Locations, Programs, Prospects, and Groups, authenticated with OAuth 2.0 against the Daxko Partners token service.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zenplanner.png
layout: provider
modified: '2026-10-06'
name: Zen Planner
nav: Providers
network: true
overview: 'Zen Planner publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Classes API, Groups API, Locations API, and 4 more. Tagged areas include Fitness, Gym Management, Studio Management, Martial Arts, and Membership.


  The Zen Planner catalog on APIs.io includes 1 Spectral governance ruleset.


  Zen Planner''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Zen Planner Plans Pricing
  plan_count: 4
  slug: zenplanner-plans-pricing
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Zen Planner API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: zenplanner-rules
scopes:
- name: Zen Planner Scopes
  scope_count: 0
  slug: zenplanner-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.23
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.3
    developer_ergonomics: 14.0
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 24.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/zenplanner/zenplanner-2026-09-02T171615.png
security:
- kind: authentication
  name: Zen Planner Authentication
  slug: zenplanner-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Zen Planner Domain Security
  slug: zenplanner-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zenplanner
tags:
- Fitness
- Gym Management
- Studio Management
- Martial Arts
- Membership
- Scheduling
- Class Booking
- Daxko
website: https://zenplanner.com/
---
