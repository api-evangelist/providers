---
access_model:
  confidence: high
  label: Partner-gated · Embedded banking / BaaS (no public developer portal)
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - website
  - api-gateway-probe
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
  href: https://artifacts.apis.io/live-oak-bank/security/live-oak-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/live-oak-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.liveoak.bank/
- group: company
  title: ''
  type: Blog
  url: https://resources.liveoak.bank/blog
- group: operate
  title: ''
  type: Support
  url: https://support.liveoak.bank/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.liveoak.bank/online-privacy-notice/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/live-oak-bank
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/liveoakbank
- group: start
  title: ''
  type: SignUp
  url: https://www.liveoak.bank/get-started/
- group: agent
  href: https://artifacts.apis.io/live-oak-bank/llms/live-oak-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/live-oak-bank-llms.txt
- group: other
  href: https://artifacts.apis.io/live-oak-bank/privacy/live-oak-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/live-oak-bank-privacy-policy.yml
created: '2026-07-23'
description: 'Live Oak Bank (Live Oak Banking Company) is a digital, branchless, North Carolina state-chartered commercial bank founded in 2008 and headquartered in Wilmington, NC, operating as the primary subsidiary of Live Oak Bancshares, Inc. (NYSE: LOB). It is the largest originator of U.S. Small Business Administration (SBA) 7(a) loans in the country and serves small businesses in all 50 states with SBA and commercial lending, high-yield business and personal savings, CDs, and business checking with treasury services. Technology-forward for a bank of its size, Live Oak runs a cloud-native Finxact core (now Fiserv) with an Apiture-based digital banking platform, and in 2024 launched an in-house embedded-banking / Banking-as-a-Service (BaaS) program that lets software companies deliver Live Oak deposit and payment products to their own customers. Its API surface is real but partner-gated: a production AWS API gateway operates at api.liveoak.bank (returning MissingAuthenticationToken to
  unauthenticated callers, with Live-Oak-specific lob-identity-id / lob-foreign-entity-id headers), but Live Oak publishes no public self-serve developer portal, no downloadable OpenAPI/Swagger, and no public API reference. Consumer-permissioned data access is available through account aggregators rather than a first-party public API, and no FDX participation or CFPB Section 1033 data-access posture is publicly documented.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Live Oak Bank
nav: Providers
network: true
overview: 'Live Oak Bank is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Small Business Lending, and SBA.


  Live Oak Bank''s developer surface includes engineering blog, support, signup flow, and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 20.4
      score: 6.6
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/live-oak-bank/live-oak-bank-2026-07-25T225349.png
security:
- kind: domain-security
  name: Live Oak Bank Domain Security
  slug: live-oak-bank-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: live-oak-bank
tags:
- Financial Services
- Banking
- United States
- Small Business Lending
- SBA
- Embedded Banking
- Banking as a Service
- Digital Bank
- Open Finance
website: https://www.liveoak.bank/
---
