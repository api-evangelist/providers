---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/aidora/security/aidora-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aidora-trust-center.yml
- group: other
  href: https://artifacts.apis.io/aidora/hosts/aidora-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aidora-hosts.yml
- group: other
  href: https://artifacts.apis.io/aidora/vendors/aidora-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aidora-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.getaidora.com/
- group: start
  title: ''
  type: Login
  url: https://app.getaidora.com/login
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getaidora.com/
- group: auth
  href: https://artifacts.apis.io/aidora/security/aidora-trust-center.yml
  title: ''
  type: Compliance
  url: security/aidora-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/aidora/security/aidora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aidora-domain-security.yml
- group: design
  href: https://artifacts.apis.io/aidora/lifecycle/aidora-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aidora-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/aidora/rate-limits/aidora-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aidora-rate-limits.yml
coverage:
  checked: '2026-09-14'
  detail: Aidora was acquired by Paylocity on 2026-07-09 and getaidora.com is now a single holding page that returns the same "Aidora is now part of Paylocity" notice for every path, including paths that never existed; the former site, which never had a developer section in the first place, is gone, and only the tenant login and the Vanta trust center still serve real content.
  evidence:
  - status: 200
    url: https://www.getaidora.com/
  - status: 200
    url: https://www.getaidora.com/definitely-not-a-real-path-zzq123
  - status: 200
    url: https://www.getaidora.com/openapi.json
  - status: 404
    url: https://getaidora.com/.well-known/api-catalog
  - status: 200
    url: https://trust.getaidora.com/
  reason: defunct
  state: none
created: '2026-09-14'
description: Aidora was an AI-native leave-of-absence management platform for HR teams, founded in 2023 in San Francisco by Rhiana Gademsky and Anant Agarwal. The product automated the highly regulated leave lifecycle — eligibility determination across federal FMLA plus state paid-family-and-medical-leave programs, compliance forms, documentation, return-to-work planning and payroll coordination — through a natural-language interaction model employees could use by voice or text. Aidora raised roughly $2.7M in seed funding from Team Ignite Ventures and Fractal Software. On 9 July 2026 Paylocity acquired Aidora and folded its absence-management capabilities into the Paylocity HR platform; getaidora.com is now a single acquisition notice and the company no longer operates an independent product surface. Aidora never published a public developer portal, API reference or machine-readable contract.
image: https://app.getaidora.com/images/logo-aidora-paylocity.png
layout: provider
modified: '2026-09-14'
name: Aidora
nav: Providers
network: true
overview: Aidora is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Leave Management, Absence Management, and HR Compliance.
plans:
- name: Aidora Plans Pricing
  plan_count: 0
  slug: aidora-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Aidora Rate Limits
  slug: aidora-rate-limits
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 18.8
      score: 8.4
      weight: 0.15
    base: 10.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.66
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aidora/aidora-2026-10-11T093249.png
security:
- kind: domain-security
  name: Aidora Domain Security
  slug: aidora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Aidora Trust Center
  slug: aidora-trust-center
  summary_line: SOC 2 Type II, HIPAA
slug: aidora
tags:
- Company
- Human Resources
- Leave Management
- Absence Management
- HR Compliance
- Workforce
- Artificial Intelligence
- Software-as-a-Service
- Acquired
website: https://www.getaidora.com/
---
