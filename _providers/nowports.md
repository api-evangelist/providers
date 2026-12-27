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
- group: company
  title: ''
  type: Blog
  url: https://blog.nowports.com/es
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.nowports.com/es/rss.xml
- group: auth
  href: https://artifacts.apis.io/nowports/security/nowports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nowports-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/nowports/security/nowports-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nowports-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://nowports.com/en/security
- group: company
  title: ''
  type: Website
  url: https://nowports.com/
- group: start
  title: ''
  type: Login
  url: https://app.nowports.com/
- group: operate
  title: ''
  type: Support
  url: https://nowports.com/en/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nowports.com/en/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nowports.com/en/privacy-policy
created: '2026-07-17'
description: Nowports is a digital freight forwarder for Latin America, offering technology-enabled international logistics across ocean, air, and ground freight. Its Centraliza platform centralizes shipment tracking, document management, and alerts, while adjacent services cover cargo insurance and GPS tracking (Protege) and inventory financing and factoring (Financia). Backed by Partech and Y Combinator, Nowports serves importers and exporters on major trade routes through its authenticated web app at app.nowports.com. As of this profile Nowports exposes no public developer API, SDK, or developer portal; access is via its authenticated web platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nowports.png
layout: provider
modified: '2026-10-06'
name: Nowports
nav: Providers
network: true
overview: 'Nowports is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freight Forwarding, Logistics, Supply Chain, and Shipping.


  Nowports'' developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 7.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.97
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  previous_composite: 7.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nowports/nowports-2026-08-07T185644.png
security:
- kind: domain-security
  name: Nowports Domain Security
  slug: nowports-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Nowports Vulnerability Disclosure
  slug: nowports-vulnerability-disclosure
  summary_line: Hackerone
slug: nowports
tags:
- Company
- Freight Forwarding
- Logistics
- Supply Chain
- Shipping
- International Trade
- Latin America
website: https://nowports.com/
---
