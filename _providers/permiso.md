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
- description: Permiso provides identity security APIs, but documentation requires login.
  name: Permiso API
  slug: permiso-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/permiso/hosts/permiso-hosts.yml
  title: ''
  type: Hosts
  url: hosts/permiso-hosts.yml
- group: other
  href: https://artifacts.apis.io/permiso/vendors/permiso-vendors.yml
  title: ''
  type: Vendors
  url: vendors/permiso-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://permiso.io/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://permiso.io/security/?hsLang=en
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://permiso.io/legal/privacy
- group: auth
  href: https://artifacts.apis.io/permiso/security/permiso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/permiso-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://permiso.io/
- group: docs
  title: ''
  type: Documentation
  url: https://permiso.io/resources/
- group: company
  title: ''
  type: Blog
  url: https://permiso.io/blog
- group: company
  title: ''
  type: About
  url: https://permiso.io/about
- group: commercial
  href: https://artifacts.apis.io/permiso/terms/permiso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/permiso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/permiso/privacy/permiso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/permiso-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/permiso/eligibility/permiso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/permiso-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/permiso/ai-preferences/permiso-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/permiso-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/permiso/data-license/permiso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/permiso-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Documentation requires login to view API reference, blocking contract discovery.
  evidence:
  - status: 302
    url: https://docs.permiso.io/password?redirect=%2F
  reason: sales-gate
  state: gated
created: '2026-10-29'
description: Permiso Security provides a platform that discovers, protects, and defends human, non-human, and AI identities across cloud and on‑prem environments. It offers real‑time identity threat detection, risk scoring, and automated response to prevent account takeover, privilege abuse, and other identity‑based attacks. The solution integrates with major identity providers and supports comprehensive visibility, prioritized risk reduction, and proactive defense for both user and machine identities.
layout: provider
modified: '2026-10-29'
name: Permiso
nav: Providers
network: true
overview: 'Permiso is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Identity, Artificial Intelligence, and Cloud.


  Permiso''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 15.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.42
  coverage:
    artifact_dirs: 15
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/permiso/permiso-2026-11-03T141135.png
security:
- kind: domain-security
  name: Permiso Domain Security
  slug: permiso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: permiso
tags:
- Company
- Security
- Identity
- Artificial Intelligence
- Cloud
website: https://permiso.io/
---
