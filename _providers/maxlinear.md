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
  href: https://artifacts.apis.io/maxlinear/security/maxlinear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxlinear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.maxlinear.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.maxlinear.com/support/technical-documentation
- group: operate
  title: ''
  type: Support
  url: https://www.maxlinear.com/support/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.maxlinear.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maxlinear.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maxlinear.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/maxlinear/terms/maxlinear-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maxlinear-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maxlinear/privacy/maxlinear-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maxlinear-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maxlinear/eligibility/maxlinear-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maxlinear-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/maxlinear/data-license/maxlinear-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maxlinear-data-license.yml
created: '2026-07-17'
description: 'MaxLinear, Inc. (NASDAQ: MXL) is a fabless semiconductor company headquartered in Carlsbad, California that designs radio-frequency (RF), high-performance analog, and mixed-signal communications systems-on-chip (SoCs) for critical network infrastructure, the connected home, and industrial and multi-market applications. Its products integrate RF, analog, mixed-signal, digital signal processing, security engines, data compression, networking, and power management into single chips that power cable and fiber broadband modems, Wi-Fi 6/7 and wireline home routers, optical transceivers, 4G/5G base-station and backhaul infrastructure, and high-speed data-center interconnects. MaxLinear exposes developer surface primarily as hardware/firmware SDKs and C APIs (for example the Panther Storage Acceleration SDK and the MxL890x Raw Acceleration API) delivered with its silicon, along with design tools, simulation models, and a technical documentation library — it does not publish a public
  web/REST API. This profile was surfaced as a Battery Ventures portfolio company and enriched from public sources.'
image: https://www.maxlinear.com/img/maxlinear-logo.svg
layout: provider
modified: '2026-07-20'
name: MaxLinear
nav: Providers
network: true
overview: 'MaxLinear is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Semiconductors, Connectivity, Broadband, and Infrastructure.


  MaxLinear''s developer surface includes documentation, support, engineering blog, and 8 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maxlinear/maxlinear-2026-07-25T230443.png
security:
- kind: domain-security
  name: MaxLinear Domain Security
  slug: maxlinear-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: maxlinear
tags:
- Company
- Semiconductors
- Connectivity
- Broadband
- Infrastructure
- Networking
- Hardware
- SDK
website: https://www.maxlinear.com
---
