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
  href: https://artifacts.apis.io/ebacon/hosts/ebacon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ebacon-hosts.yml
- group: other
  href: https://artifacts.apis.io/ebacon/vendors/ebacon-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ebacon-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://info.ebacon.com/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://ebacon.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ebacon.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://ebacon.com/management
- group: auth
  href: https://artifacts.apis.io/ebacon/security/ebacon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ebacon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ebacon.com/
- group: commercial
  href: https://artifacts.apis.io/ebacon/terms/ebacon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ebacon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ebacon/privacy/ebacon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ebacon-privacy-policy.yml
coverage:
  checked: '2026-10-28'
  detail: No public developer program or API documentation was found on the eBacon website.
  evidence:
  - status: 200
    url: https://ebacon.com
  reason: no-developer-program
  state: none
created: '2026-10-28'
description: eBacon provides certified payroll software tailored for construction contractors, handling prevailing wage payroll, fringe benefits, tax management, and compliance reporting. Their platform automates WH-347 and state certified payroll reports, integrates with accounting packages, and offers field operations tools such as time‑and‑attendance, job costing, and worker certifications. eBacon aims to keep contractors audit‑ready with real‑time insights and a comprehensive suite of HR and benefits management features.
layout: provider
modified: '2026-10-28'
name: eBacon
nav: Providers
network: true
overview: eBacon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payroll, Construction, Software, Compliance, and Human Resources.
random_paper: 16
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 18.8
      score: 16.3
      weight: 0.15
    base: 10.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 9.5
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ebacon/ebacon-2026-11-03T131249.png
security:
- kind: domain-security
  name: eBacon Domain Security
  slug: ebacon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ebacon
tags:
- Payroll
- Construction
- Software
- Compliance
- Human Resources
website: https://ebacon.com/
---
