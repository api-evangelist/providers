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
  href: https://artifacts.apis.io/astroscale/hosts/astroscale-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astroscale-hosts.yml
- group: other
  href: https://artifacts.apis.io/astroscale/vendors/astroscale-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astroscale-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.astroscale.com/en/news
- group: other
  title: ''
  type: Leadership
  url: https://astroscale.com/de/ir/management/info
- group: auth
  href: https://artifacts.apis.io/astroscale/security/astroscale-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astroscale-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.astroscale.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.astroscale.com/en/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.astroscale.com/en/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.astroscale.com/en/contact
- group: commercial
  href: https://artifacts.apis.io/astroscale/terms/astroscale-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/astroscale-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/astroscale/privacy/astroscale-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/astroscale-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/astroscale/eligibility/astroscale-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/astroscale-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/astroscale/data-license/astroscale-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/astroscale-data-license.yml
coverage:
  checked: 2026-09-26
  detail: Unable to resolve api.astroscale.com or locate any OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 0
    url: https://api.astroscale.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Astroscale provides on‑orbit servicing and space sustainability solutions, offering end‑to‑end services such as mission licensing, spectrum acquisition, insurance, and operations for debris removal and satellite life‑extension. The company aims to accelerate space development while ensuring long‑term orbital sustainability for future generations.
image: https://images.ctfassets.net/k5fy2axdrsqr/3M0Ep5FG4nrFilGMY2R9me/636adf872fbbf6d5c04fa88cd31024f8/black_white_logo.png
layout: provider
modified: '2026-09-26'
name: Astroscale
nav: Providers
network: true
overview: 'Astroscale is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Space, Sustainability, On-Orbit Servicing, and Debris‑removal.


  Astroscale''s developer surface includes support and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.42
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/astroscale/astroscale-2026-10-11T100632.png
security:
- kind: domain-security
  name: Astroscale Domain Security
  slug: astroscale-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: astroscale
tags:
- Company
- Space
- Sustainability
- On-Orbit Servicing
- Debris‑removal
website: https://www.astroscale.com
---
