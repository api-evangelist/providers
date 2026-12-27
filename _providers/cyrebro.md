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
- group: auth
  href: https://artifacts.apis.io/cyrebro/well-known/cyrebro-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cyrebro-status-security.txt
- group: agent
  href: https://artifacts.apis.io/cyrebro/well-known/cyrebro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cyrebro-well-known.yml
- group: other
  href: https://artifacts.apis.io/cyrebro/hosts/cyrebro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cyrebro-hosts.yml
- group: other
  href: https://artifacts.apis.io/cyrebro/vendors/cyrebro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cyrebro-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cyrebro.io/terms-and-conditions/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cyrebro.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cyrebro.io/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.cyrebro.io/media
- group: start
  title: ''
  type: Login
  url: https://partners.cyrebro.io/s/login/?language=en_US&ec=302&startURL=%2Fs%2F
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CYREBRO
- group: auth
  href: https://artifacts.apis.io/cyrebro/security/cyrebro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cyrebro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cyrebro.io
- group: commercial
  href: https://artifacts.apis.io/cyrebro/terms/cyrebro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cyrebro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cyrebro/privacy/cyrebro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cyrebro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cyrebro/eligibility/cyrebro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cyrebro-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cyrebro/data-license/cyrebro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cyrebro-data-license.yml
coverage:
  checked: '2026-10-22'
  detail: No public developer program or API documentation is available on cyrebro.com.
  evidence:
  - status: 200
    url: https://cyrebro.com
  reason: no-developer-program
  state: none
created: '2026-10-21'
description: Cyrebro provides a Hyper‑SIEM autonomous security operations platform for managed service providers and MSSPs. It ingests telemetry from hundreds of vendors, auto‑triages alerts, and runs agentic investigations, delivering verdicts in seconds with minimal human interaction. The solution aims to replace legacy SIEMs with an AI‑driven, end‑to‑end SOC operating system.
layout: provider
modified: '2026-10-21'
name: Cyrebro
nav: Providers
network: true
overview: Cyrebro is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, SOC, Artificial Intelligence, Managed Service, and SIEM.
random_paper: 38
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 17.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 13
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 28.6
  previous_composite: 18.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cyrebro/cyrebro-2026-11-03T125956.png
security:
- kind: domain-security
  name: Cyrebro Domain Security
  slug: cyrebro-domain-security
  summary_line: TLSv1.3 · DMARC
slug: cyrebro
tags:
- Security
- SOC
- Artificial Intelligence
- Managed Service
- SIEM
- Automation
website: https://www.cyrebro.io
---
