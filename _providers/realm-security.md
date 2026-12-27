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
- group: agent
  href: https://artifacts.apis.io/realm-security/llms/realm-security-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realm-security-llms.txt
- group: other
  href: https://artifacts.apis.io/realm-security/hosts/realm-security-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/realm-security-hosts.yml
- group: other
  href: https://artifacts.apis.io/realm-security/vendors/realm-security-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/realm-security-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realm.security/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://support.realm.security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realm.security/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/realm-security
- group: company
  title: ''
  type: Blog
  url: https://realm.security/blog/
- group: auth
  href: https://artifacts.apis.io/realm-security/security/realm-security-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realm-security-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realm.security
coverage:
  checked: '2026-12-24'
  detail: Domain realmsecurity.com is for sale with no operational site or API documentation
  evidence:
  - status: 200
    url: https://realmsecurity.com
  reason: not-a-software-company
  state: none
created: '2026-12-20'
description: Realm Security provides a SOC‑aware security data pipeline that ingests, enriches, and routes telemetry from sources such as firewalls, EDR, and cloud services into destinations like SIEMs and data lakes. The platform offers products including Realm Platform, Clarity AI, Privacy Guard, and Data Haven, helping organizations reduce log volume, maintain detection coverage, and lower costs while ensuring data integrity and compliance.
image: https://realm.security/wp-content/uploads/2026/06/Realm-Security-Site-Image-1.png
layout: provider
modified: '2026-12-20'
name: Realm Security
nav: Providers
network: true
overview: 'Realm Security is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Security, SOC, Data Pipeline, Cloud, and SIEM.


  Realm Security''s developer surface includes support, engineering blog, and 8 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.97
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Realm Security Domain Security
  slug: realm-security-domain-security
  summary_line: TLSv1.3 · DMARC
slug: realm-security
tags:
- Security
- SOC
- Data Pipeline
- Cloud
- SIEM
website: https://realm.security
---
