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
api_count: 1
apis:
- description: API for Keye's AI‑powered due‑diligence platform.
  name: Keye Diligence Platform API
  slug: keye-diligence-platform-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/keye/hosts/keye-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keye-hosts.yml
- group: other
  href: https://artifacts.apis.io/keye/vendors/keye-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keye-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.keye.co/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.keye.co/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keye.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/keye/security/keye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.keye.co
- group: docs
  title: ''
  type: Documentation
  url: https://www.keye.co/diligence-platform
- group: company
  title: ''
  type: Blog
  url: https://www.keye.co/blog
- group: company
  title: ''
  type: About
  url: https://www.keye.co/company
created: '2026-12-18'
description: Keye provides AI‑powered due‑diligence solutions that transform raw deal documents into structured, investor‑ready outputs. By automating data extraction, performing real‑time calculations, and surfacing actionable insights, Keye enables faster, more accurate investment analysis, reducing manual effort from days to minutes.
image: https://cdn.prod.website-files.com/656dedb745265caf68ffa8ed/68876615bf3bd2964fbe8275_Opengraph-home.png
layout: provider
modified: '2026-12-18'
name: Keye
nav: Providers
network: true
overview: 'Keye is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Due Diligence, Fintech, and Automation.


  Keye''s developer surface includes support, documentation, engineering blog, and 7 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Keye Domain Security
  slug: keye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keye
tags:
- Company
- Artificial Intelligence
- Due Diligence
- Fintech
- Automation
website: https://www.keye.co
---
