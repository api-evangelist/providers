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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/asha-health/hosts/asha-health-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asha-health-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.asha.health/partners/tos
- group: docs
  title: ''
  type: Documentation
  url: https://developer.asha.health/
- group: auth
  href: https://artifacts.apis.io/asha-health/security/asha-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asha-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asha.health
coverage:
  checked: '2026-12-10'
  detail: MCP endpoint https://api.asha.health/mcp returns 401, indicating API requires authentication.
  evidence:
  - status: 401
    url: https://api.asha.health/mcp
  reason: auth-required
  state: gated
created: '2026-12-09'
description: Asha Health helps medical practices and health systems launch their own AI-powered clinic, offering automated patient triage, diagnostic assistance, and revenue generation tools. The platform aims to fill care gaps, improve efficiency, and empower providers with scalable AI solutions for modern healthcare delivery.
image: https://framerusercontent.com/images/7fSrvmWD05GsvIcnkcJtwOR3K4.png
layout: provider
modified: '2026-12-09'
name: Asha Health
nav: Providers
network: true
overview: 'Asha Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Telehealth, and Startups.


  Asha Health''s developer surface includes documentation and 4 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    base: 8.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.38
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Asha Health Domain Security
  slug: asha-health-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: asha-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Telehealth
- Startups
website: https://asha.health
---
