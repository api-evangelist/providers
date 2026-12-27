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
  url: https://www.captain-eye.com/
- group: other
  title: ''
  type: Product
  url: https://www.captain-eye.com/product
- group: company
  title: ''
  type: About
  url: https://www.captain-eye.com/about
- group: other
  title: ''
  type: Resources
  url: https://www.captain-eye.com/resources
- group: operate
  title: ''
  type: Support
  url: https://www.captain-eye.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://app.captain-eye.com/
- group: other
  title: ''
  type: MobileApp
  url: https://play.google.com/store/apps/details?id=com.captaineye.mobile
- group: auth
  href: https://artifacts.apis.io/captains-eye/security/captains-eye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captains-eye-domain-security.yml
created: '2026-07-17'
description: Captain's Eye is a Haifa, Israel-based maritime AI company (founded 2020 by Uri Ben Dor and Doron Oizerovich, backed by Techstars) that delivers real-time video analytics software for maritime and industrial safety. Its SaaS platform connects to existing CCTV cameras, radar, and thermal sensors aboard merchant vessels, yachts, cruise ships, ports, and on-land petrochemical and energy sites, applying custom neural networks and commercial AI models to detect fires, smoke, leaks, sea pollution, missing protective gear, unauthorized access, and equipment failures. It provides real-time alerts, remote monitoring, incident documentation, and operational data collection, monitoring 5,000+ cameras and having detected 100,000+ events. Access is delivered through a private web application and mobile apps rather than a public developer API.
image: https://cdn.prod.website-files.com/673b2aab07b7098ca69d93dd/673b30c40cf3ad16d4a2fc3a_Webclip.png
layout: provider
modified: '2026-07-18'
name: Captain's Eye
nav: Providers
network: true
overview: 'Captain''s Eye is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maritime, Video Analytics, Artificial Intelligence, and Computer Vision.


  Captain''s Eye''s developer surface includes support and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.93
  coverage:
    artifact_dirs: 3
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/captains-eye/captains-eye-2026-07-25T204456.png
security:
- kind: domain-security
  name: Captain's Eye Domain Security
  slug: captains-eye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: captains-eye
tags:
- Company
- Maritime
- Video Analytics
- Artificial Intelligence
- Computer Vision
- Safety
- Monitoring
- Shipping
website: https://www.captain-eye.com/
---
