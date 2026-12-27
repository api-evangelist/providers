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
  url: https://sweetlabs.com
- group: commercial
  title: ''
  type: TermsOfService
  url: http://r.sweetlabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: http://r.sweetlabs.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/sweetlabs/security/sweetlabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sweetlabs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sweetlabs/terms/sweetlabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sweetlabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sweetlabs/privacy/sweetlabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sweetlabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sweetlabs/eligibility/sweetlabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sweetlabs-eligibility.yml
created: '2026-07-17'
description: 'SweetLabs is a San Diego-based software company that builds consumer applications and app-distribution, discovery, and personalization software for device manufacturers (OEMs), helping them differentiate their PCs and devices through preloaded and recommended app experiences. The company is backed by Google Ventures (GV). It operates as a corporate and consumer-software business: its public web presence is a marketing and careers site, and as of this enrichment pass SweetLabs does not publish a public developer API, SDK, MCP server, or developer portal, so no API artifacts were harvested. This profile captures the identity and domain-security posture that could be verified from its public surface.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sweetlabs.png
layout: provider
modified: '2026-07-21'
name: SweetLabs
nav: Providers
network: true
overview: SweetLabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Software, App Distribution, and Device Manufacturers.
random_paper: 10
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 9.5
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
screenshot: https://apis.io/screenshots/sweetlabs/sweetlabs-2026-09-02T161344.png
security:
- kind: domain-security
  name: SweetLabs Domain Security
  slug: sweetlabs-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sweetlabs
tags:
- Company
- Enterprise
- Software
- App Distribution
- Device Manufacturers
- Consumer Software
- OEM
website: https://sweetlabs.com
---
