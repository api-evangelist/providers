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
  href: https://artifacts.apis.io/peerstreet/security/peerstreet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peerstreet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.peerstreet.com
created: '2026-07-17'
description: PeerStreet was a two-sided marketplace for real estate debt investing that connected individual and institutional investors with short-term, high-yield real estate loans originated by a nationwide network of private lenders. The platform let investors build diversified portfolios of loan positions, earn monthly interest, and access loan-level documentation and performance data, along with a "Pocket" cash account and self-directed IRA options for accredited investors. Operating as a licensed California finance lender (License 60DBO-45398) and backed by a16z, PeerStreet transacted more than $5B across 47 states before filing for Chapter 11 bankruptcy in June 2023. The company is profiled in the API Evangelist network as an a16z portfolio company; no public developer program, API reference, or machine-readable API surface was found during enrichment.
image: https://kinlane-productions2.s3.amazonaws.com/api-evangelist-site/company-logos/peerstreet.png
layout: provider
modified: '2026-09-16'
name: PeerStreet
nav: Providers
network: true
overview: PeerStreet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Fintech, Lending, and Investing.
random_paper: 11
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 4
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
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/peerstreet/peerstreet-2026-09-02T150941.png
security:
- kind: domain-security
  name: PeerStreet Domain Security
  slug: peerstreet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: peerstreet
tags:
- Company
- Real Estate
- Fintech
- Lending
- Investing
- Marketplace
- Crowdfunding
- a16z Portfolio
- Defunct
website: https://www.peerstreet.com
---
