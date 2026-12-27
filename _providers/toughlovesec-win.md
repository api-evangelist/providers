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
- description: Provides autonomous AI‑driven penetration testing and security assessments for dental, medical and behavioral‑health practices.
  name: Tough Love Security API
  slug: tough-love-security-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/toughlovesec-win/llms/toughlovesec-win-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toughlovesec-win-llms.txt
- group: auth
  href: https://artifacts.apis.io/toughlovesec-win/well-known/toughlovesec-win-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/toughlovesec-win-security.txt
- group: agent
  href: https://artifacts.apis.io/toughlovesec-win/well-known/toughlovesec-win-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/toughlovesec-win-well-known.yml
- group: other
  href: https://artifacts.apis.io/toughlovesec-win/hosts/toughlovesec-win-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toughlovesec-win-hosts.yml
- group: other
  href: https://artifacts.apis.io/toughlovesec-win/vendors/toughlovesec-win-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toughlovesec-win-vendors.yml
- group: auth
  href: https://artifacts.apis.io/toughlovesec-win/security/toughlovesec-win-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toughlovesec-win-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.toughlovesec.win/
created: '2026-11-26'
description: Tough Love Security provides autonomous AI‑driven penetration testing and security assessments for dental, medical and behavioral‑health practices. Their platform combines automated reconnaissance, vulnerability analysis and human‑verified reporting to deliver HIPAA‑compliant pentest reports within 24 hours, with a 30‑day money‑back guarantee. Services include API testing, OWASP Top 10 coverage, remediation guidance, and ongoing quarterly assessments.
layout: provider
modified: '2026-11-26'
name: Tough Love Security
nav: Providers
network: true
overview: Tough Love Security is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Security, Penetration Testing, Healthcare, Artificial Intelligence, and Automation.
random_paper: 3
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 12.1
      score: 6.8
      weight: 0.15
    base: 7.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tough Love Security Domain Security
  slug: toughlovesec-win-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toughlovesec-win
tags:
- Security
- Penetration Testing
- Healthcare
- Artificial Intelligence
- Automation
website: https://www.toughlovesec.win/
---
