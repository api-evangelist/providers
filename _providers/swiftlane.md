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
- group: auth
  href: https://artifacts.apis.io/swiftlane/security/swiftlane-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swiftlane-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/swiftlane/llms/swiftlane-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/swiftlane-llms.txt
- group: agent
  href: https://artifacts.apis.io/swiftlane/well-known/swiftlane-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/swiftlane-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://www.swiftlane.com/
- group: company
  title: ''
  type: Blog
  url: https://swiftlane.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.swiftlane.com/
- group: build
  title: ''
  type: Integrations
  url: https://swiftlane.com/integrations/
created: '2026-07-17'
description: Swiftlane is a San Francisco-based physical security company providing cloud-based access control and video intercom systems for multifamily residential and commercial buildings. Its touchless, mobile-first platform combines face recognition, mobile and key-card credentials, visitor PIN access, vehicle readers, smart locks, and a centralized cloud management dashboard with access logs, user management, and remote unlock. Swiftlane publishes a customer product site, a large blog, and an Intercom-hosted help center, but exposes no public developer API, OpenAPI, SDKs, or webhooks; integrations are delivered through partners such as Okta, Azure, Google Workspace, and Eagle Eye.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/swiftlane.png
layout: provider
modified: '2026-07-21'
name: Swiftlane
nav: Providers
network: true
overview: 'Swiftlane is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Access Control, Physical Security, Video Intercom, and Smart Buildings.


  Swiftlane''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 4.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.37
      facet: regulatory
      mean: 17.9
      score: 2.1
      weight: 0.15
    base: 6.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.57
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
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 4.6
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/swiftlane/swiftlane-2026-09-02T161356.png
security:
- kind: domain-security
  name: Swiftlane Domain Security
  slug: swiftlane-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: swiftlane
tags:
- Company
- Access Control
- Physical Security
- Video Intercom
- Smart Buildings
- Facial Recognition
- PropTech
- IoT
website: https://www.swiftlane.com/
---
