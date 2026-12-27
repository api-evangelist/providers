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
  href: https://artifacts.apis.io/carbon-capture/hosts/carbon-capture-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carbon-capture-hosts.yml
- group: other
  href: https://artifacts.apis.io/carbon-capture/vendors/carbon-capture-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carbon-capture-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carboncapture.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carboncapture.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.carboncapture.com/newsroom
- group: auth
  href: https://artifacts.apis.io/carbon-capture/security/carbon-capture-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbon-capture-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carboncapture.com/
- group: commercial
  href: https://artifacts.apis.io/carbon-capture/terms/carbon-capture-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/carbon-capture-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/carbon-capture/privacy/carbon-capture-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carbon-capture-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carbon-capture/eligibility/carbon-capture-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/carbon-capture-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/carbon-capture/ai-preferences/carbon-capture-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/carbon-capture-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/carbon-capture/data-license/carbon-capture-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/carbon-capture-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: No machine‑readable API specification was found on the company’s website or API hosts.
  evidence:
  - status: 200
    url: https://www.carboncapture.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: Carbon Capture Inc. provides direct air capture (DAC) technology to remove CO₂ from the atmosphere and store it underground. Founded in 2022, the company offers modular, scalable DAC systems, sells carbon removal credits, and operates large‑scale projects such as the multi‑megaton Project Bison in Wyoming. It aims to accelerate the transition to net‑zero by delivering cost‑effective carbon removal solutions for industrial and corporate customers.
image: https://www.carboncapture.com/hubfs/cci-OG-default.jpg
layout: provider
modified: '2026-10-07'
name: Carbon Capture
nav: Providers
network: true
overview: Carbon Capture is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Direct Air Capture, Carbon Removal, Climate Tech, and Clean Energy.
random_paper: 30
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.76
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carbon-capture/carbon-capture-2026-11-03T123248.png
security:
- kind: domain-security
  name: Carbon Capture Domain Security
  slug: carbon-capture-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: carbon-capture
tags:
- Company
- Direct Air Capture
- Carbon Removal
- Climate Tech
- Clean Energy
website: https://www.carboncapture.com/
---
