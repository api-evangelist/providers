---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
  href: https://artifacts.apis.io/shippio/security/shippio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shippio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shippio.io/en/
- group: operate
  title: ''
  type: Support
  url: https://service.shippio.io/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shippio.io/privacy-policy/
- group: other
  href: https://artifacts.apis.io/shippio/privacy/shippio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shippio-privacy-policy.yml
created: '2026-07-17'
description: Shippio is a Japanese logistics-technology company positioning itself as "Japan's first digital forwarder." It provides cloud-based SaaS for visualizing and streamlining international trade and freight-forwarding operations, combining domain expertise with AI-era digital technology. Its product line includes Shippio Forwarding (a digital forwarding service), Shippio Cargo (trade-management SaaS for shippers/importers-exporters), and Shippio Works (trade-management SaaS for logistics operators), delivered through a multi-sided platform that connects shippers and operators. The company is backed by 500 Global. As of this enrichment pass Shippio publishes no public developer portal, API documentation, SDKs, or pricing; its APIs are internal platform APIs referenced only in engineering job postings, so this profile is identity-only with no public API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shippio.png
layout: provider
modified: '2026-07-21'
name: Shippio
nav: Providers
network: true
overview: 'Shippio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Freight Forwarding, Supply Chain, and International Trade.


  Shippio''s developer surface includes support and 4 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 6.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.78
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shippio/shippio-2026-09-02T155232.png
security:
- kind: domain-security
  name: Shippio Domain Security
  slug: shippio-domain-security
  summary_line: TLSv1.3 · DMARC
slug: shippio
tags:
- Company
- Logistics
- Freight Forwarding
- Supply Chain
- International Trade
- Shipping
- Software-as-a-Service
- Japan
website: https://www.shippio.io/en/
---
