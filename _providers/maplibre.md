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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: API reference for MapLibre GL JS library providing vector tile rendering and map interaction.
  name: MapLibre GL JS API
  slug: maplibre-gl-js-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/maplibre/maplibre/blob/main/SECURITY_POLICY.txt
- group: agent
  href: https://artifacts.apis.io/maplibre/llms/maplibre-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maplibre-llms.txt
- group: auth
  href: https://artifacts.apis.io/maplibre/well-known/maplibre-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maplibre-security.txt
- group: agent
  href: https://artifacts.apis.io/maplibre/well-known/maplibre-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maplibre-well-known.yml
- group: other
  href: https://artifacts.apis.io/maplibre/hosts/maplibre-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maplibre-hosts.yml
- group: other
  href: https://artifacts.apis.io/maplibre/vendors/maplibre-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maplibre-vendors.yml
- group: build
  href: https://artifacts.apis.io/maplibre/packages/maplibre-packages.yml
  title: ''
  type: SDKs
  url: packages/maplibre-packages.yml
- group: build
  href: https://artifacts.apis.io/maplibre/packages/maplibre-packages.yml
  title: ''
  type: Packages
  url: packages/maplibre-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://maplibre.org/maplibre-native/android/examples/getting-started/
- group: auth
  href: https://artifacts.apis.io/maplibre/security/maplibre-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maplibre-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maplibre/security/maplibre-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maplibre-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maplibre.org/
- group: docs
  title: ''
  type: Documentation
  url: https://maplibre.org/maplibre-gl-js/docs
- group: docs
  title: ''
  type: APIReference
  url: https://maplibre.org/maplibre-gl-js/docs
- group: operate
  title: ''
  type: Roadmap
  url: https://maplibre.org/roadmap
- group: company
  title: ''
  type: Blog
  url: https://maplibre.org/news
- group: operate
  title: ''
  type: Support
  url: https://maplibre.org/community
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maplibre
coverage:
  checked: '2026-11-16'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://maplibre.org/maplibre-gl-js/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: MapLibre is an open-source mapping organization that develops free libraries and tools for web and mobile map rendering. It provides high-performance, GPU‑accelerated vector tile rendering via MapLibre GL JS, native C++ libraries, and style specifications, enabling developers to build custom maps and geospatial applications.
image: https://maplibre.org/img/share-image.png
layout: provider
modified: '2026-11-16'
name: MapLibre
nav: Providers
network: true
overview: 'MapLibre is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mapping, Open Source, Geospatial, and JavaScript.


  MapLibre''s developer surface includes getting-started guide, documentation, API reference, engineering blog, support, and 13 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.49
      facet: regulatory
      mean: 15.1
      score: 11.8
      weight: 0.15
    base: 18.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.06
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 42.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.8
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MapLibre Domain Security
  slug: maplibre-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: MapLibre Vulnerability Disclosure
  slug: maplibre-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: maplibre
tags:
- Company
- Mapping
- Open Source
- Geospatial
- JavaScript
website: https://maplibre.org/
---
