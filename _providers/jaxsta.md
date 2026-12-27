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
  href: https://artifacts.apis.io/jaxsta/hosts/jaxsta-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jaxsta-hosts.yml
- group: other
  href: https://artifacts.apis.io/jaxsta/vendors/jaxsta-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jaxsta-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.jaxsta.com/
- group: auth
  href: https://artifacts.apis.io/jaxsta/security/jaxsta-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jaxsta-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jaxsta.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jaxsta.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jaxsta.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support@jaxsta.com
- group: commercial
  href: https://artifacts.apis.io/jaxsta/terms/jaxsta-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jaxsta-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jaxsta/privacy/jaxsta-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jaxsta-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jaxsta/eligibility/jaxsta-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jaxsta-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jaxsta/ai-preferences/jaxsta-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jaxsta-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jaxsta/data-license/jaxsta-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jaxsta-data-license.yml
coverage:
  checked: '2026-10-12'
  detail: The OpenAPI endpoint returns HTML from a Framer site, not a machine‑readable spec.
  evidence:
  - status: 200
    url: https://jaxsta.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-12'
description: Jaxsta is a music industry data platform that aggregates official metadata from record labels, distributors, and rights owners. The service provides verified artist, release, and credit information to creators, partners, and industry members. As of 2024, Jaxsta entered hibernation under Vinyl Group, pausing commercial operations while preserving its underlying database and technology for future use. The platform remains a valuable source of authoritative music data for integration via APIs and data services.
layout: provider
modified: '2026-10-12'
name: Jaxsta
nav: Providers
network: true
overview: 'Jaxsta is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Data, and Platform.


  Jaxsta''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.45
  coverage:
    artifact_dirs: 12
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 35.7
    operational_transparency: 0.0
  previous_composite: 11.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jaxsta/jaxsta-2026-11-03T134130.png
security:
- kind: domain-security
  name: Jaxsta Domain Security
  slug: jaxsta-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jaxsta
tags:
- Company
- Music
- Data
- Platform
website: https://jaxsta.com/
---
