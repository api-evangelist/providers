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
- group: other
  href: https://artifacts.apis.io/eclear/hosts/eclear-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eclear-hosts.yml
- group: other
  href: https://artifacts.apis.io/eclear/vendors/eclear-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eclear-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eclear/security/eclear-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eclear-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://equityzen.com/company/eclear
- group: docs
  title: ''
  type: Documentation
  url: https://eclear.com/knowledge
- group: docs
  title: ''
  type: APIReference
  url: https://eclear.com/product/vat-classification/
- group: start
  title: ''
  type: GettingStarted
  url: https://eclear.com/product/checkvat-id/
- group: operate
  title: ''
  type: Support
  url: https://eclear.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://eclear.com/newsroom/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eclear.com/privacy-policy/
- group: other
  title: ''
  type: Imprint
  url: https://eclear.com/imprint/
created: '2026-11-30'
description: eClear AG provides a comprehensive tax technology platform for VAT and customs compliance across Europe. Their suite includes real‑time VAT rate validation, automated filing, customs classification, and AI‑driven tools, all integrated via APIs and SAP plug‑ins. Serving businesses of all sizes, eClear ensures audit‑proof documentation, supports EU‑27, Switzerland and the UK, and offers a developer portal for seamless integration.
layout: provider
modified: '2026-11-30'
name: eClear AG
nav: Providers
network: true
overview: 'eClear AG is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  eClear AG''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 6 more developer resources.'
random_paper: 20
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 12.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 6
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: eClear AG Domain Security
  slug: eclear-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eclear
tags:
- Company
website: https://equityzen.com/company/eclear
---
