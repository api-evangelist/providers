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
  href: https://artifacts.apis.io/mewe/hosts/mewe-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mewe-hosts.yml
- group: other
  href: https://artifacts.apis.io/mewe/vendors/mewe-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mewe-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.mewe.com/hc/en-us
- group: company
  title: ''
  type: Newsroom
  url: https://about.mewe.com/category/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sgrouples/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mewe.com/quickstart
- group: auth
  href: https://artifacts.apis.io/mewe/security/mewe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mewe-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mewe.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mewe.com/api-docs
- group: docs
  title: ''
  type: Documentation
  url: https://mewe.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://mewe.com/api-docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mewe.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mewe.com/privacy
- group: commercial
  href: https://artifacts.apis.io/mewe/terms/mewe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mewe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mewe/privacy/mewe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mewe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mewe/eligibility/mewe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mewe-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mewe/ai-preferences/mewe-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mewe-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mewe/data-license/mewe-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mewe-data-license.yml
created: '2026-10-26'
description: MeWe is a social networking platform focused on privacy and user control, offering ad‑free communication, groups, and content sharing. It emphasizes no targeted ads, no spyware, and robust privacy settings, positioning itself as a next‑gen alternative to mainstream social media.
image: https://cdn.mewe.com/assets/images/logos/mewe-512.jpg
layout: provider
modified: '2026-10-26'
name: MeWe
nav: Providers
network: true
overview: 'MeWe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Privacy, Networking, and Communications.


  MeWe''s developer surface includes support, getting-started guide, documentation, API reference, and 14 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 11.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.93
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mewe/mewe-2026-11-03T135546.png
security:
- kind: domain-security
  name: MeWe Domain Security
  slug: mewe-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mewe
tags:
- Company
- Social
- Privacy
- Networking
- Communications
website: https://mewe.com/
---
