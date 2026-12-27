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
  url: https://revivn.com
- group: start
  title: ''
  type: Login
  url: https://revivn.com/sign-in
- group: operate
  title: ''
  type: Support
  url: https://revivn.com/faq
- group: company
  title: ''
  type: Blog
  url: https://revivn.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revivn.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revivn.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/revivn
- group: auth
  href: https://artifacts.apis.io/revivn/security/revivn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revivn-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/revivn/terms/revivn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revivn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revivn/privacy/revivn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revivn-privacy-policy.yml
created: '2026-07-17'
description: Revivn provides an integrated hardware lifecycle platform for managing end-of-life IT equipment. The company handles secure device pickup, certified data sanitization and destruction, and redistribution of usable hardware to underserved communities through nonprofit partnerships. Its software surface (the Revivn App at app.revivn.com) lets IT and asset-management teams schedule retrievals, track chain-of-custody, generate compliance and sustainability reporting, and — per Revivn's marketing — integrate Revivn's API with their IT software stack for customized workflows. No public developer portal, API reference, OpenAPI, or SDK is published; the integration API appears to be a private, enterprise-only surface. Revivn is a 500 Global portfolio company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/revivn.png
layout: provider
modified: '2026-07-20'
name: Revivn
nav: Providers
network: true
overview: 'Revivn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IT Asset Disposition, ITAD, Hardware Lifecycle, and E-Waste Recycling.


  Revivn''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.42
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 13.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/revivn/revivn-2026-09-02T153725.png
security:
- kind: domain-security
  name: Revivn Domain Security
  slug: revivn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revivn
tags:
- Company
- IT Asset Disposition
- ITAD
- Hardware Lifecycle
- E-Waste Recycling
- Data Sanitization
- Sustainability
- Device Management
website: https://revivn.com
---
