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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.boingo.com/security
- group: agent
  href: https://artifacts.apis.io/boingo-wireless/well-known/boingo-wireless-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boingo-wireless-well-known.yml
- group: other
  href: https://artifacts.apis.io/boingo-wireless/hosts/boingo-wireless-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boingo-wireless-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.boingo.com/terms-of-use-fr/
- group: operate
  title: ''
  type: Support
  url: https://support.boingo.com/s/
- group: auth
  title: ''
  type: Security
  url: https://www.boingo.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.boingo.com/privacy-policy-fr/
- group: other
  title: ''
  type: Leadership
  url: https://www.boingo.com/leadership/
- group: auth
  href: https://artifacts.apis.io/boingo-wireless/security/boingo-wireless-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/boingo-wireless-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/boingo-wireless/security/boingo-wireless-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boingo-wireless-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.boingo.com/
- group: commercial
  href: https://artifacts.apis.io/boingo-wireless/terms/boingo-wireless-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boingo-wireless-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boingo-wireless/privacy/boingo-wireless-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boingo-wireless-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boingo-wireless/compliance/boingo-wireless-compliance.yml
  title: ''
  type: Attestations
  url: compliance/boingo-wireless-compliance.yml
- group: other
  href: https://artifacts.apis.io/boingo-wireless/eligibility/boingo-wireless-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boingo-wireless-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/boingo-wireless/ai-preferences/boingo-wireless-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/boingo-wireless-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/boingo-wireless/data-license/boingo-wireless-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boingo-wireless-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://my.boingo.com/mcp
  - status: 401
    url: https://support.boingo.com/mcp/v1
  - status: 200
    url: https://www.boingo.com/
  reason: no-developer-program
  state: none
created: '2026-10-22'
description: Boingo Wireless designs, builds and operates wireless networks, offering converged 5G, DAS, small cell, Wi‑Fi, private 5G, tower and public‑safety solutions. It provides these services to venues and properties such as airports, sports stadiums, hospitals, military bases, commercial real‑estate and multifamily communities. The company tailors connectivity to the operational needs of each environment to enable reliable, high‑speed wireless access.
image: https://corpsitev2-golden-prod.s3.amazonaws.com/wp-content/uploads/2025/05/Icon-5G-DAS-And-Small-Cells.svg
layout: provider
modified: '2026-10-22'
name: Boingo Wireless
nav: Providers
network: true
overview: 'Boingo Wireless is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wireless, 5G, DAS, Wi-Fi, and Venues.


  Boingo Wireless'' developer surface includes support and 16 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 12.1
      score: 21.3
      weight: 0.15
    base: 16.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.34
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boingo-wireless/boingo-wireless-2026-11-03T122125.png
security:
- kind: domain-security
  name: Boingo Wireless Domain Security
  slug: boingo-wireless-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Boingo Wireless Trust Center
  slug: boingo-wireless-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: boingo-wireless
tags:
- Wireless
- 5G
- DAS
- Wi-Fi
- Venues
- Healthcare
- Military
- Airports
website: https://www.boingo.com/
---
