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
- group: company
  title: ''
  type: Website
  url: https://pathspot.com/
- group: auth
  href: https://artifacts.apis.io/pathspot/security/pathspot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pathspot-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://pathspot.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://pathspot.com/faq/
- group: operate
  title: ''
  type: Contact
  url: https://pathspot.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pathspot.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pathspot.com/terms-of-service/
created: '2026-07-17'
description: PathSpot Technologies provides a health-and-safety operating system for restaurants, commercial kitchens, food manufacturers, cafeterias, and hospitality venues. Its flagship HandScanner uses light-based spectroscopy to detect harmful contaminants on employees' hands in about two seconds after washing and drying. Alongside the scanner, PathSpot's SafetySuite bundles real-time temperature monitoring (PowerTemp), digital task management (PowerTasks), and food labeling (PowerLabels), rolling the data up into the SafetySuite Hub dashboard with analytics, automated compliance reporting, email reports, text alerts, and optional API-based data integration. PathSpot markets API integration as a data-delivery feature of SafetySuite but publishes no public developer portal, API reference, OpenAPI, or SDKs as of this profile.
image: https://pathspot.com/wp-content/uploads/2020/09/PathSpot-Logo-RGB-Horizontal-1.0.0-1-e1600793653493.png
layout: provider
modified: '2026-07-20'
name: PathSpot
nav: Providers
network: true
overview: 'PathSpot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Safety, Hand Hygiene, Restaurant Technology, and Food Service.


  PathSpot''s developer surface includes engineering blog, support, and 5 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
  coverage:
    artifact_dirs: 5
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pathspot/pathspot-2026-08-07T191551.png
security:
- kind: domain-security
  name: PathSpot Domain Security
  slug: pathspot-domain-security
  summary_line: TLSv1.3
slug: pathspot
tags:
- Company
- Food Safety
- Hand Hygiene
- Restaurant Technology
- Food Service
- Compliance
- Temperature Monitoring
- IoT
website: https://pathspot.com/
---
