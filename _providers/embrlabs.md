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
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for Embr Labs services
  name: Embr Labs API
  slug: embr-labs-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/embrlabs/llms/embrlabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/embrlabs-llms.txt
- group: agent
  href: https://artifacts.apis.io/embrlabs/well-known/embrlabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/embrlabs-well-known.yml
- group: other
  href: https://artifacts.apis.io/embrlabs/hosts/embrlabs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/embrlabs-hosts.yml
- group: other
  href: https://artifacts.apis.io/embrlabs/vendors/embrlabs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/embrlabs-vendors.yml
- group: build
  href: https://artifacts.apis.io/embrlabs/packages/embrlabs-packages.yml
  title: ''
  type: SDKs
  url: packages/embrlabs-packages.yml
- group: build
  href: https://artifacts.apis.io/embrlabs/packages/embrlabs-packages.yml
  title: ''
  type: Packages
  url: packages/embrlabs-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.embrlabs.com/en-US
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/embrlabs
- group: auth
  href: https://artifacts.apis.io/embrlabs/security/embrlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embrlabs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://embrlabs.com
coverage:
  checked: '2026-12-01'
  detail: Main site returns a JavaScript shell with no machine‑readable API spec
  evidence:
  - status: 200
    url: https://embrlabs.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Embrlabs (operating as Embr Labs) creates wearable personal temperature control devices, most notably the Embr Wave smart cooling and warming wristband. The company offers hardware, mobile apps for iOS and Android, and a cloud service that lets users customize thermal experiences for comfort, sleep, stress relief, and hot‑flash management. Headquartered in Boston, Massachusetts, Embr Labs serves consumers worldwide seeking wellness through precise temperature modulation.
image: http://embrlabs.com/cdn/shop/files/embr_wave_personal_thermostat_b1777c43-8363-4a1e-95bb-a1376e86e9b4.jpg?v=1701880405
layout: provider
modified: '2026-12-01'
name: Embrlabs
nav: Providers
network: true
overview: 'Embrlabs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wearables, Wellness, Temperature, and Consumer.


  Embrlabs'' developer surface includes support and 9 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 9.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.6
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Embrlabs Domain Security
  slug: embrlabs-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: embrlabs
tags:
- Company
- Wearables
- Wellness
- Temperature
- Consumer
website: https://embrlabs.com
---
