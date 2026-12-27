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
  href: https://artifacts.apis.io/pricesmart/security/pricesmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pricesmart-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pricesmart
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/price-smart
- group: company
  title: ''
  type: Website
  url: https://www.pricesmart.com
description: PriceSmart is a membership warehouse club operating in Latin America and the Caribbean, offering quality merchandise at low prices to members across its international warehouse club locations.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pricesmart.png
layout: provider
modified: '2026-04-28'
name: Pricesmart
nav: Providers
network: true
overview: Pricesmart is profiled on the [APIs.io](https://apis.io/) network.
press:
- date: ''
  title: PriceSmart, Inc. to Streamline Pricing and Promotion ...
  url: https://www.dcvelocity.com/articles/59591-pricesmart-inc-to-streamline-pricing-and-promotion-planning-with-relex-solutions
- date: ''
  title: 'Gray Media Vs Pricesmart: Which is a Better Buy? AI Stock ...'
  url: https://danelfin.com/stocks/GTN-gray-media-vs-PSMT-pricesmart-compare
- date: ''
  title: PriceSmart, Inc. (PSMT) Q2 2026 Earnings Call Transcript
  url: https://seekingalpha.com/article/4889590-pricesmart-inc-psmt-q2-2026-earnings-call-transcript
- date: ''
  title: PriceSmart Announces 11.1% Increase to Annual Dividend ...
  url: https://www.prnewswire.com/news-releases/pricesmart-announces-11-1-increase-to-annual-dividend-and-voting-results-from-the-2026-annual-meeting-of-stockholders-302680757.html
- date: ''
  title: PriceSmart, Inc. Selects RELEX Solutions to Optimize Their ...
  url: https://www.relexsolutions.com/news/pricesmart-inc-selects-relex-solutions-to-optimize-their-supply-chain-and-retail-planning/
random_paper: 2
score:
  band: minimal
  composite: 1.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 3.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.35
  coverage:
    artifact_dirs: 7
    catalog_earned: 14.0
    catalog_earned_first_party: 0.0
    catalog_gap: 101.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 25.0
    operational_transparency: 4.8
  previous_composite: 1.4
  provenance: null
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
screenshot: https://apis.io/screenshots/pricesmart/pricesmart-2026-06-20T192101.png
security:
- kind: domain-security
  name: Pricesmart Domain Security
  slug: pricesmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pricesmart
website: https://www.pricesmart.com
---
