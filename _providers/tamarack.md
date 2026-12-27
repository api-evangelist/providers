---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Tamarack Software platform.
  name: Tamarack API
  slug: tamarack-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/tamarack/well-known/tamarack-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tamarack-well-known.yml
- group: other
  href: https://artifacts.apis.io/tamarack/hosts/tamarack-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tamarack-hosts.yml
- group: other
  href: https://artifacts.apis.io/tamarack/vendors/tamarack-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tamarack-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tamarack/security/tamarack-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tamarack-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tamaracksoftware.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tamaracksoftware.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tamaracksoftware.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://tamarackapp.com/
- group: operate
  title: ''
  type: Support
  url: https://www.tamaracksoftware.com/security
- group: commercial
  href: https://artifacts.apis.io/tamarack/terms/tamarack-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tamarack-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tamarack/privacy/tamarack-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tamarack-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tamarack/eligibility/tamarack-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tamarack-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tamarack/data-license/tamarack-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tamarack-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Developer documentation redirects to a login page, preventing unauthenticated access.
  evidence:
  - status: 302
    url: https://tamarackapp.com/developers
  reason: partner-login
  state: gated
created: '2026-10-29'
description: Tamarack Software delivers a modern, cloud‑based platform for mill operators to optimize inventory, sales, shipping, and financial workflows. The solution provides real‑time dashboards, automated freight calculations, and role‑based access to streamline production decisions and improve profitability for lumber mills. It integrates with existing ERP systems and offers customizable reporting to meet industry compliance standards.
image: https://cdn.prod.website-files.com/6544fd0ddc90b20138e710f5/6553b00723bbf91e22b7ea58_Home-new.png
layout: provider
modified: '2026-10-29'
name: Tamarack
nav: Providers
network: true
overview: 'Tamarack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Mill Management, Software, Cloud, and Inventory.


  Tamarack''s developer surface includes signup flow, support, and 11 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 21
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
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.9
  provenance:
    conformance: unknown
    mcp: derived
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
screenshot: https://apis.io/screenshots/tamarack/tamarack-2026-11-03T144310.png
security:
- kind: authentication
  name: Tamarack Authentication
  slug: tamarack-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Tamarack Domain Security
  slug: tamarack-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tamarack
tags:
- Mill Management
- Software
- Cloud
- Inventory
website: https://www.tamaracksoftware.com/
---
