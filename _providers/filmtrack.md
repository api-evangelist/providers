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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  title: City National Bank
  type: ParentCompany
  url: https://apis.io/providers/city-national-bank/
- group: company
  title: ''
  type: Website
  url: https://filmtrack.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.filmtrack.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.filmtrack.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://filmtrackapp.zendesk.com/hc/en-us
- group: design
  href: https://artifacts.apis.io/filmtrack/lifecycle/filmtrack-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/filmtrack-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/filmtrack/security/filmtrack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filmtrack-domain-security.yml
created: '2026-07-17'
description: FilmTrack is a cloud-based content and rights management platform for the media and entertainment industry, streamlining the intellectual property lifecycle from project inception through distribution. Its software gives distributors and studios a holistic view of the data behind rights, availabilities, contracts, invoicing, licensing, revenue recognition, royalties, and workflow management. Founded in 1996 by Jason Kassin and headquartered in Studio City, California, FilmTrack was acquired by City National Bank in 2019 and now operates alongside Rightsline. Its API-first architecture enables integration with ERP and financial systems such as SAP and NetSuite, and an event bus for change-driven automation. Customers include Lionsgate, Miramax, Focus Features, Starz, and Screen Australia.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/filmtrack.png
layout: provider
modified: '2026-07-19'
name: FilmTrack
nav: Providers
network: true
overview: 'FilmTrack is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Entertainment, Media and Entertainment, Rights Management, and Royalties.


  FilmTrack''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.58
      facet: regulatory
      mean: 15.1
      score: 4.6
      weight: 0.15
    base: 6.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.27
  coverage:
    artifact_dirs: 4
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FilmTrack Domain Security
  slug: filmtrack-domain-security
  summary_line: no transport/DNS hardening detected
slug: filmtrack
tags:
- Company
- Entertainment
- Media and Entertainment
- Rights Management
- Royalties
- Licensing
- Content Management
- Intellectual Property
- Contracts
- Revenue Recognition
website: https://filmtrack.com/
---
