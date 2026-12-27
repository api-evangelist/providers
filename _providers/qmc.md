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
  type: BlogRSS
  url: https://www.qmctelecom.com/feed/
- group: auth
  href: https://artifacts.apis.io/qmc/security/qmc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qmc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qmctelecom.com
- group: company
  title: ''
  type: About
  url: https://www.qmctelecom.com/about-us/
- group: company
  title: ''
  type: Careers
  url: https://www.qmctelecom.com/careers/
- group: operate
  title: ''
  type: Support
  url: https://www.qmctelecom.com/contact-us/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qmctelecom.com/privacy-policy/
created: '2026-07-17'
description: QMC Telecom is a provider of shared telecommunications infrastructure for mobile networks, operating across Brazil, Mexico, Colombia, Peru, and Chile. The company develops, owns, operates, and leases indoor connectivity solutions, street-level solutions (SLS), and towers, rooftops, and special sites, positioning itself as a partner in 5G network densification. Originally surfaced as a portfolio company of Accel and added to the API Evangelist network as a stub, this is a hardware and telecommunications-infrastructure company that publishes no public developer or API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/qmc.png
layout: provider
modified: '2026-10-06'
name: QMC
nav: Providers
network: true
overview: 'QMC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Telecommunications, Infrastructure, and Mobile Network.


  QMC''s developer surface includes support and 6 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.3
      facet: regulatory
      mean: 20.4
      score: 5.1
      weight: 0.15
    base: 7.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.17
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 5.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qmc/qmc-2026-09-02T152523.png
security:
- kind: domain-security
  name: QMC Domain Security
  slug: qmc-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qmc
tags:
- Company
- Hardware
- Telecommunications
- Infrastructure
- Mobile Network
- 5G
- Towers
- Latin America
website: https://www.qmctelecom.com
---
