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
  href: https://artifacts.apis.io/echostar/security/echostar-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/echostar-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/echostar/security/echostar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/echostar-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/echostar-corporation
- group: company
  title: ''
  type: Website
  url: https://www.echostar.com
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.echostar.com
- group: company
  title: ''
  type: Newsroom
  url: https://www.echostar.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.echostar.com/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.echostar.com/contact
created: '2026-03-21'
description: 'EchoStar Corporation (Nasdaq: SATS) is a global, fully integrated communications and content delivery leader and provider of technology, spectrum, and connectivity. Through its DISH, Boost Mobile, Hughes, and EchoStar Mobile brands, EchoStar delivers satellite communications, wireless services, and IoT connectivity to consumers, enterprises, governments, and aviation customers worldwide.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/echostar.png
layout: provider
modified: '2026-04-28'
name: EchoStar
nav: Providers
network: true
overview: EchoStar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Communications, Connectivity, Fortune 500, IoT, and Satellite.
press:
- date: ''
  title: Press Releases | Investor Relations
  url: https://ir.echostar.com/index.php/press-releases?mobile=../&page=23
- date: ''
  title: Latest SATS News - EchoStar Mobile Partners with Jersey Teleco...
  url: https://www.stocktitan.net/news/SATS/page-27.html
- date: ''
  title: EchoStar Case Study
  url: https://cloud.google.com/customers/echostar
- date: ''
  title: EchoStar Announces Spectrum Sale and Hybrid Mobile ...
  url: https://www.prnewswire.com/news-releases/echostar-announces-spectrum-sale-and-hybrid-mobile-network-operator-mno-agreement-steps-toward-resolving-federal-communications-commissions-fcc-inquiries-302538317.html
- date: ''
  title: EchoStar Corporation | Englewood CO
  url: https://www.facebook.com/EchoStar/
random_paper: 17
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 6.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.13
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 9.5
  previous_composite: 6.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/echostar/echostar-2026-06-20T180424.png
security:
- kind: domain-security
  name: EchoStar Domain Security
  slug: echostar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EchoStar Vulnerability Disclosure
  slug: echostar-vulnerability-disclosure
  summary_line: Bugcrowd
slug: echostar
tags:
- Communications
- Connectivity
- Fortune 500
- IoT
- Satellite
- Wireless
website: https://www.echostar.com
---
