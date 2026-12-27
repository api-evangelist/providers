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
  url: https://asset-vault.com/
- group: company
  title: ''
  type: Blog
  url: https://asset-vault.com/blog
- group: auth
  href: https://artifacts.apis.io/assetvault/security/assetvault-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assetvault-domain-security.yml
created: '2026-07-17'
description: AssetVault is a London-based consumer fintech platform that helps individuals and families catalogue, protect, and grow their valuable assets in one secure digital vault. It spans physical items (homes, vehicles, jewelry), digital assets (passwords, investment portfolios), and financial holdings, layering on digital estate planning (eWill), insurance claims support, analytics, and concierge services. The platform emphasizes bank-grade security with encrypted transmission, two-factor authentication, and biometric access, and is available as an App Store, Google Play, and web app. Added to the API Evangelist network as a Techstars portfolio company; no public API surface is published yet.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/assetvault.png
layout: provider
modified: '2026-07-18'
name: AssetVault
nav: Providers
network: true
overview: 'AssetVault is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Wealth Management, Estate Planning, and Asset Management.


  AssetVault''s developer surface includes engineering blog and 2 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.49
      facet: regulatory
      mean: 16.6
      score: 0.0
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.79
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/assetvault/assetvault-2026-07-25T201441.png
security:
- kind: domain-security
  name: AssetVault Domain Security
  slug: assetvault-domain-security
  summary_line: TLSv1.3
slug: assetvault
tags:
- Company
- Fintech
- Wealth Management
- Estate Planning
- Asset Management
- Insurance
- Personal Finance
website: https://asset-vault.com/
---
