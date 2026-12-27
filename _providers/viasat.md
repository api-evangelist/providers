---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.viasat.com
  baseurl_source: declared
  description: Viasat API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Viasat API
  slug: viasat-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/viasat/plans/viasat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/viasat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/viasat/rules/viasat-rules.yml
  title: ''
  type: Spectral
  url: rules/viasat-rules.yml
- group: design
  href: https://artifacts.apis.io/viasat/vocabulary/viasat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/viasat-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/viasat/conformance/viasat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/viasat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/viasat/well-known/viasat-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viasat-well-known.yml
- group: other
  href: https://artifacts.apis.io/viasat/hosts/viasat-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/viasat-hosts.yml
- group: other
  href: https://artifacts.apis.io/viasat/vendors/viasat-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/viasat-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.viasat.com/supplier-information/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.viasat.com/satellite-internet/help/
- group: auth
  title: ''
  type: Security
  url: https://www.viasat.com/government/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viasat.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.viasat.com/satellite-internet/plans/
- group: company
  title: ''
  type: Newsroom
  url: https://www.viasat.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.viasat.com/about/company/leadership/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.viasat.com/
- group: auth
  href: https://artifacts.apis.io/viasat/security/viasat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viasat-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Viasat
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/viasat
- group: company
  title: ''
  type: Website
  url: https://www.viasat.com
created: '2026-05-05'
description: Viasat is a global communications company providing satellite‑based internet, networking, and connectivity solutions for residential, commercial, aviation, government, and defense customers. The firm designs, builds and operates satellite constellations, ground infrastructure, and advanced networking services that enable high‑speed broadband, in‑flight connectivity, and secure communications worldwide.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/viasat.png
layout: provider
modified: '2026-05-05'
name: Viasat
nav: Providers
network: true
overview: 'Viasat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Satellite, Internet, Connectivity, Aviation, and Government.


  The Viasat catalog on APIs.io includes 1 Spectral governance ruleset.


  Viasat''s developer surface includes support, pricing, documentation, and 16 more developer resources.'
plans:
- name: Viasat Plans Pricing
  plan_count: 3
  slug: viasat-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Viasat API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: viasat-rules
score:
  band: thin
  composite: 29.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.15
      facet: regulatory
      mean: 13.3
      score: 27.6
      weight: 0.15
    base: 27.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.47
  coverage:
    artifact_dirs: 15
    catalog_earned: 51.8
    catalog_earned_first_party: 12.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 28.6
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 0.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viasat/viasat-2026-06-20T201040.png
security:
- kind: domain-security
  name: Viasat Domain Security
  slug: viasat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viasat
tags:
- Satellite
- Internet
- Connectivity
- Aviation
- Government
website: https://www.viasat.com
---
