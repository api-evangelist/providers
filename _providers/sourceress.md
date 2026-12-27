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
  href: https://artifacts.apis.io/sourceress/hosts/sourceress-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sourceress-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sourceress/security/sourceress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourceress-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://sourceress.com/
coverage:
  checked: '2026-12-23'
  detail: The Webflow-hosted www.sourceress.com (and app./blog./api.sourceress.com) no longer complete a TLS handshake, the Wayback Machine records the homepage as a Webflow 404 continuously since October 2023, and the last live site (2022) offered only a sign-in and a demo request with no developer program.
  evidence:
  - status: 301
    url: http://www.sourceress.com/
  - status: null
    url: https://www.sourceress.com/
  - status: null
    url: https://app.sourceress.com/
  - status: 404
    url: http://web.archive.org/web/20231208112201/https://www.sourceress.com/
  - status: 200
    url: http://web.archive.org/web/20220924054458/https://www.sourceress.com/
  reason: defunct
  state: none
created: '2026-12-23'
description: 'Sourceress was a Y Combinator-backed recruiting technology company that offered an AI-driven candidate sourcing platform: role-calibrated sourcing models, automated drip outreach, diversity talent pools and candidate intelligence, integrating with LinkedIn and ATS systems such as Greenhouse. The company''s Webflow-hosted site at www.sourceress.com has served a 404 since late 2023 and its hosts no longer complete a TLS handshake, so the company is recorded as defunct; it never published a public API or developer program.'
layout: provider
modified: '2026-12-23'
name: Sourceress
nav: Providers
network: true
overview: Sourceress is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Sourcing, Human Resources, and Artificial Intelligence.
random_paper: 22
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sourceress Domain Security
  slug: sourceress-domain-security
  summary_line: no transport/DNS hardening detected
slug: sourceress
tags:
- Company
- Recruiting
- Sourcing
- Human Resources
- Artificial Intelligence
- Defunct
website: http://sourceress.com/
---
