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
  href: https://artifacts.apis.io/green-plains/security/green-plains-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/green-plains-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/green-plains-inc
- group: company
  title: ''
  type: Website
  url: https://www.gpreinc.com
- group: company
  title: ''
  type: Investor Relations
  url: https://investor.gpreinc.com
created: '2026-03-24'
description: Green Plains is a vertically integrated ethanol producer that operates ethanol plants, grain handling and storage facilities, and a cattle-feeding operation. No public APIs are documented.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/green-plains.png
layout: provider
modified: '2026-04-28'
name: Green Plains
nav: Providers
network: true
overview: Green Plains is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Biofuel, Ethanol, Agriculture, Energy, and Fortune 1000.
press:
- date: ''
  title: GPRE Dividends at Risk? — The Surprising SEC Filings Green ...
  url: https://moneysense.ai/sec-filings/company/gpre
- date: ''
  title: Green Plains Announces Leadership Transition
  url: https://greenstocknews.com/news/nasdaq/gpre/green-plains-inc-announces-leadership-transition
- date: ''
  title: United, Tallgrass, and Green Plains Form Joint Venture to ...
  url: https://www.prnewswire.com/news-releases/united-tallgrass-and-green-plains-form-joint-venture-to-develop-new-sustainable-aviation-fuel-technology-using-ethanol-301734695.html
- date: ''
  title: Green Plains Inc. (GPRE) Q1 2026 Earnings Call Transcript
  url: https://seekingalpha.com/article/4902414-green-plains-inc-gpre-q1-2026-earnings-call-transcript
- date: ''
  title: Green Plains Inc. (GPRE) reports earnings - Quartz
  url: https://qz.com/green-plains-inc-gpre-reports-earnings-1851758511
random_paper: 21
score:
  band: minimal
  composite: 2.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.84
      facet: regulatory
      mean: 13.2
      score: 0.9
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.09
  coverage:
    artifact_dirs: 6
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  previous_composite: 2.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/green-plains/green-plains-2026-06-20T182351.png
security:
- kind: domain-security
  name: Green Plains Domain Security
  slug: green-plains-domain-security
  summary_line: TLSv1.3 · DMARC
slug: green-plains
tags:
- Biofuel
- Ethanol
- Agriculture
- Energy
- Fortune 1000
website: https://www.gpreinc.com
---
