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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/chomps/well-known/chomps-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/chomps-clarity-security.txt
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: agent
  href: https://artifacts.apis.io/chomps/llms/chomps-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chomps-llms.txt
- group: agent
  href: https://artifacts.apis.io/chomps/well-known/chomps-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chomps-well-known.yml
- group: other
  href: https://artifacts.apis.io/chomps/hosts/chomps-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chomps-hosts.yml
- group: other
  href: https://artifacts.apis.io/chomps/vendors/chomps-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chomps-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chomps.com/pages/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.chomps.com/en-US
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chomps.com/pages/privacy-notice
- group: docs
  title: ''
  type: Documentation
  url: https://dev.chomps.com/
- group: auth
  href: https://artifacts.apis.io/chomps/security/chomps-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chomps-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chomps/security/chomps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chomps-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chomps.com
- group: commercial
  href: https://artifacts.apis.io/chomps/terms/chomps-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chomps-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chomps/privacy/chomps-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chomps-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chomps/eligibility/chomps-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chomps-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chomps/ai-preferences/chomps-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chomps-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chomps/data-license/chomps-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chomps-data-license.yml
created: '2026-10-08'
description: Chomps is a snack food company offering 100% grass‑fed beef jerky sticks and other paleo‑friendly, Whole30‑approved meat snacks. Founded to provide convenient, high‑protein, low‑carb snacks, Chomps sells a variety of beef, chicken, turkey, and venison jerky sticks through its online store and retail partners. The brand emphasizes sustainable sourcing and clean ingredients, catering to health‑conscious consumers seeking portable, flavorful protein options.
image: http://chomps.com/cdn/shop/files/chomps-logo-sharing.jpg?v=1789678049
layout: provider
modified: '2026-10-08'
name: Chomps
nav: Providers
network: true
overview: 'Chomps is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food, Snacks, Beef, and Paleo.


  Chomps'' developer surface includes support, documentation, and 16 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 15.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.19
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
    developer_ergonomics: 4.7
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 16.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chomps/chomps-2026-11-03T124113.png
security:
- kind: domain-security
  name: Chomps Domain Security
  slug: chomps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chomps Vulnerability Disclosure
  slug: chomps-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: chomps
tags:
- Company
- Food
- Snacks
- Beef
- Paleo
website: https://chomps.com
---
