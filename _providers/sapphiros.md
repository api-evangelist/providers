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
  href: https://artifacts.apis.io/sapphiros/llms/sapphiros-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sapphiros-llms.txt
- group: other
  href: https://artifacts.apis.io/sapphiros/hosts/sapphiros-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sapphiros-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.sapphiros.com/media
- group: auth
  href: https://artifacts.apis.io/sapphiros/security/sapphiros-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sapphiros-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sapphiros.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sapphiros.com/privacy-policy
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.sapphiros.com
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Sapphiros is a diagnostics company focused on delivering low‑cost, easy‑to‑use, scalable molecular and lateral‑flow tests for consumer and clinical markets. Their mission is to provide universal access to rapid diagnostics, leveraging in‑house molecular reagents, printed electronics, and extreme‑volume manufacturing capabilities. They offer handheld 1‑step molecular devices, digital lateral‑flow platforms, blood collection and detection solutions, and a range of capabilities spanning visual lateral flow to printed electronics, serving both public health and commercial needs.
image: https://www.sapphiros.com/img/asset/c29jaWFsX2ltYWdlcy9zY3JlZW5jYXB0dXJlLXNhcHBoaXJvcy0yMDI1LTExLTE3LTE1XzMyXzM0LnBuZw/screencapture-sapphiros-2025-11-17-15_32_34.png?w=1200&h=630&fit=crop&s=794e50c44e3c5506c4e0ec2d37e389e2
layout: provider
modified: '2026-12-21'
name: Sapphiros
nav: Providers
network: true
overview: Sapphiros is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Diagnostics, Molecular Testing, Lateral Flow, Healthcare, and Manufacturing.
random_paper: 25
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 12.1
      score: 3.9
      weight: 0.15
    base: 7.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sapphiros Domain Security
  slug: sapphiros-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sapphiros
tags:
- Diagnostics
- Molecular Testing
- Lateral Flow
- Healthcare
- Manufacturing
website: https://www.sapphiros.com
---
