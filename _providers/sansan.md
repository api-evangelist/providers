---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  url: https://www.sansan.com/en/
- group: company
  title: ''
  type: About
  url: https://www.sansan.com/en/company/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sansan.com/en/privacy/
- group: auth
  href: https://artifacts.apis.io/sansan/security/sansan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sansan-domain-security.yml
- group: other
  href: https://artifacts.apis.io/sansan/privacy/sansan-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sansan-privacy-policy.yml
created: '2026-07-17'
description: Sansan, Inc. is a Tokyo-based enterprise SaaS company that builds cloud contact- and business-card management software. Its flagship Sansan platform digitizes and centralizes business cards and customer contact data so sales teams can share information across the organization, surface opportunities, and integrate contact data with external systems. The company also offers the Eight business-card app and Bill One invoice-management product. As of this enrichment pass Sansan does not publish a public developer portal, API reference, or OpenAPI definition on its English or Japanese websites; this profile captures the company identity and probed domain-security posture only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sansan.png
layout: provider
modified: '2026-07-21'
name: Sansan
nav: Providers
network: true
overview: Sansan is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Contact Management, Business Cards, and CRM.
random_paper: 4
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 8.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 6.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sansan/sansan-2026-09-02T154359.png
security:
- kind: domain-security
  name: Sansan Domain Security
  slug: sansan-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sansan
tags:
- Company
- Enterprise
- Contact Management
- Business Cards
- CRM
- Sales
- Software-as-a-Service
- Japan
website: https://www.sansan.com/en/
---
