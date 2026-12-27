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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/university-of-oulu/security/university-of-oulu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/university-of-oulu-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/university-of-oulu/llms/university-of-oulu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/university-of-oulu-llms.txt
- group: auth
  href: https://artifacts.apis.io/university-of-oulu/well-known/university-of-oulu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/university-of-oulu-security.txt
- group: agent
  href: https://artifacts.apis.io/university-of-oulu/well-known/university-of-oulu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/university-of-oulu-well-known.yml
- group: other
  href: https://artifacts.apis.io/university-of-oulu/hosts/university-of-oulu-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/university-of-oulu-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.oulu.fi/fi/tietosuoja
- group: start
  title: ''
  type: Login
  url: https://www.oulu.fi/en/login
- group: auth
  href: https://artifacts.apis.io/university-of-oulu/security/university-of-oulu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/university-of-oulu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/university-of-oulu/security/university-of-oulu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/university-of-oulu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.oulu.fi/en
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.oulu.fi/en
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: The University of Oulu, founded in 1958, is a multidisciplinary research university in Finland. It educates over 14,800 students across eight faculties, conducts cutting‑edge research, and collaborates with industry and international partners to drive innovation and sustainable development.
layout: provider
modified: '2026-12-25'
name: University of Oulu
nav: Providers
network: true
overview: University of Oulu is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 38
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 10.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: University of Oulu Domain Security
  slug: university-of-oulu-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: University of Oulu Vulnerability Disclosure
  slug: university-of-oulu-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: university-of-oulu
tags:
- Company
website: https://www.oulu.fi/en
---
