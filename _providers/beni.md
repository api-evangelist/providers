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
- description: Employee benefits API
  name: Beni API
  slug: beni-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/beni/hosts/beni-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beni-hosts.yml
- group: other
  href: https://artifacts.apis.io/beni/vendors/beni-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beni-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beniglobal.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beniglobal.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.beniglobal.com/news
- group: auth
  href: https://artifacts.apis.io/beni/security/beni-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beni-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.beniglobal.com
- group: commercial
  href: https://artifacts.apis.io/beni/terms/beni-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beni-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beni/privacy/beni-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beni-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beni/eligibility/beni-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beni-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beni/ai-preferences/beni-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beni-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beni/data-license/beni-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beni-data-license.yml
coverage:
  checked: '2026-09-27'
  detail: The API documentation site returns HTML shells for spec URLs, providing no machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.beniglobal.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Beni is a global employee benefits consulting and solutions provider, offering technology-driven services that deliver below-market renewals, strategic benefits solutions, and innovative health plans. The company focuses on real relationships and best-in-class technology to help employers manage fiduciary risk and improve employee satisfaction across multiple industries.
image: https://www.beniglobal.com/opengraph-image?e87fe144f66314f5
layout: provider
modified: '2026-09-27'
name: Beni
nav: Providers
network: true
overview: Beni is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Employee Benefits, Consulting, Technology, Health, and Solutions.
random_paper: 14
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 11.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beni/beni-2026-10-11T101905.png
security:
- kind: domain-security
  name: Beni Domain Security
  slug: beni-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beni
tags:
- Employee Benefits
- Consulting
- Technology
- Health
- Solutions
website: https://www.beniglobal.com
---
