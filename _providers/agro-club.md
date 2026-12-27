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
  href: https://artifacts.apis.io/agro-club/security/agro-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agro-club-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://agro.club/ru/blog
- group: company
  title: ''
  type: Website
  url: https://agro.club/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agro-club
- group: commercial
  title: ''
  type: TermsOfService
  url: https://static.agro.club/docs/agro_club-terms_of_use.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://static.agro.club/docs/agro_club_usa-privacy_policy.pdf
created: '2026-07-17'
description: Agro.Club is a US-based agtech company operating a digital grain trading and crop marketing marketplace that connects farmers with grain buyers. The platform offers competitive bids for corn, wheat, soybeans and other grains, along with logistics (truck and rail transportation), quality control, financing, and market insights. Farmers can transact through cash, FOB or delivered, and basis contracts, plus a Firm Offer price-target monitoring service. Agro.Club serves tens of thousands of farmers and grain companies across the largest agricultural hubs. It was surfaced as a portfolio company of Speedinvest and added to the API Evangelist network. Agro.Club does not publish a public developer API, SDKs, or documentation; its api.agro.club host is a private backend that serves the company's own applications.
image: https://agro.club/favicon.ico
layout: provider
modified: '2026-10-06'
name: Agro Club
nav: Providers
network: true
overview: 'Agro Club is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, AgTech, Grain Trading, and Crop Marketing.


  Agro Club''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.48
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 8.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agro-club/agro-club-2026-08-07T161046.png
security:
- kind: domain-security
  name: Agro Club Domain Security
  slug: agro-club-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agro-club
tags:
- Company
- Agriculture
- AgTech
- Grain Trading
- Crop Marketing
- Marketplace
- Logistics
- Agriculture Finance
website: https://agro.club/
---
