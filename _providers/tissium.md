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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/tissium/llms/tissium-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tissium-llms.txt
- group: agent
  href: https://artifacts.apis.io/tissium/well-known/tissium-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tissium-well-known.yml
- group: other
  href: https://artifacts.apis.io/tissium/hosts/tissium-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tissium-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tissium.com/terms-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tissium.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://tissium.com/news/
- group: auth
  href: https://artifacts.apis.io/tissium/security/tissium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tissium-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tissium.com/
coverage:
  checked: '2026-12-23'
  detail: TISSIUM's public website provides no API documentation or machine‑readable contracts.
  evidence:
  - status: 200
    url: https://tissium.com/
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: TISSIUM develops biomorphic programmable polymers that can be adjusted to match tissue‑specific requirements and conform to surrounding tissue for reconstruction. It offers these polymer solutions for open surgery and minimally invasive procedures across therapeutic areas such as peripheral nerve, cardiovascular and gastrointestinal. The company also provides COAPTIUM® CONNECT, the first FDA‑authorized suture‑less nerve coaptation system, commercially available in the United States.
layout: provider
modified: '2026-12-23'
name: TISSIUM
nav: Providers
network: true
overview: TISSIUM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tissue Reconstruction, Biomorphic Polymers, Programmable Polymers, Nerve Coaptation, and Surgical Solutions.
random_paper: 22
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.01
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TISSIUM Domain Security
  slug: tissium-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: tissium
tags:
- Tissue Reconstruction
- Biomorphic Polymers
- Programmable Polymers
- Nerve Coaptation
- Surgical Solutions
website: https://tissium.com/
---
