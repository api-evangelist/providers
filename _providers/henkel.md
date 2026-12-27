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
  href: https://artifacts.apis.io/henkel/security/henkel-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/henkel-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/henkel/security/henkel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/henkel-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/henkel
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/henkel
- group: company
  title: ''
  type: Website
  url: https://www.henkel.com/
- group: other
  title: ''
  type: SafetyDataSheets
  url: https://mysds.henkel.com/
- group: company
  title: ''
  type: Blog
  url: https://www.henkel.com/service/en/204408/asFeed/index.xml
created: '2026-05-05'
description: A German multinational company operating in adhesives, beauty care, and laundry and home care markets. Produces well-known consumer brands alongside industrial adhesive technologies used worldwide. No public developer API or developer portal was located; Henkel operates a Safety Data Sheets product portal at mysds.henkel.com but does not publish open developer APIs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/henkel.png
layout: provider
modified: '2026-05-16'
name: Henkel
nav: Providers
network: true
overview: 'Henkel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Consumer Products, Adhesives, Personal Care, and Household Products.


  Henkel''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.32
  coverage:
    artifact_dirs: 5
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
    developer_ergonomics: 2.3
    discoverability: 39.3
    operational_transparency: 14.3
  previous_composite: 6.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/henkel/henkel-2026-06-20T182637.png
security:
- kind: domain-security
  name: Henkel Domain Security
  slug: henkel-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Henkel Vulnerability Disclosure
  slug: henkel-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: henkel
tags:
- Consumer Products
- Adhesives
- Personal Care
- Household Products
website: https://www.henkel.com/
---
