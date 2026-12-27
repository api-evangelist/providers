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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/tractive/security/tractive-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tractive-vulnerability-disclosure.yml
- group: auth
  title: Vulnerability Disclosure Policy
  type: Security
  url: https://tractive.com/en/l/vulnerability-disclosure
- group: auth
  href: https://artifacts.apis.io/tractive/security/tractive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tractive-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/tractive/well-known/tractive-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tractive-well-known.yml
- group: auth
  href: https://artifacts.apis.io/tractive/well-known/tractive-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tractive-security.txt
- group: company
  title: Tractive Website
  type: Website
  url: https://tractive.com/
- group: company
  title: Tractive Blog
  type: Blog
  url: https://tractive.com/blog/en
- group: build
  title: Tractive on GitHub
  type: GitHubOrganization
  url: https://github.com/Tractive
- group: build
  href: https://artifacts.apis.io/tractive/packages/tractive-packages.yml
  title: Community client libraries (unofficial)
  type: Packages
  url: packages/tractive-packages.yml
created: '2026-07-17'
description: Tractive is an Austrian pet-technology company, founded in October 2012 in Pasching, Austria and led by CEO Michael Hurnaus, that builds GPS location and health-monitoring trackers for dogs and cats. Its collar-attached devices (such as the DOG and CAT GPS trackers) pair with a subscription mobile app to deliver real-time worldwide location, virtual fences, activity, sleep and, more recently, resting heart-rate and respiratory-rate health intelligence to more than 1.4 million active subscribers. Tractive was acquired by Italy's Bending Spoons in 2026. Tractive does NOT publish a public developer API, SDK, or developer portal — its backend HTTP API (api.tractive.com) is private to its own apps; the only clients are unofficial, community reverse-engineered libraries. This profile enriches the company's identity for the API Evangelist network; there is no official API surface to catalog.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tractive.png
layout: provider
modified: '2026-07-21'
name: Tractive
nav: Providers
network: true
overview: 'Tractive is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Technology, GPS Tracking, IoT, and Location.


  Tractive''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 7.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.92
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 7.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tractive/tractive-2026-09-02T164034.png
security:
- kind: domain-security
  name: Tractive Domain Security
  slug: tractive-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Tractive Vulnerability Disclosure
  slug: tractive-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tractive
tags:
- Company
- Pet Technology
- GPS Tracking
- IoT
- Location
- Wearables
- Consumer Hardware
- Health Monitoring
website: https://tractive.com/
---
