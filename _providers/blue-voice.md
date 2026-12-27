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
  href: https://artifacts.apis.io/blue-voice/llms/blue-voice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/blue-voice-llms.txt
- group: other
  href: https://artifacts.apis.io/blue-voice/hosts/blue-voice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/blue-voice-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://bluevoice.io/status/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bluevoice.io/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://bluevoice.io/press/
- group: company
  title: ''
  type: Blog
  url: https://bluevoice.io/blog/
- group: auth
  href: https://artifacts.apis.io/blue-voice/security/blue-voice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/blue-voice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bluevoice.io/
coverage:
  checked: '2026-12-11'
  detail: Blue Voice provides a public‑safety AI platform but offers no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://bluevoice.io/
  reason: no-developer-program
  state: none
created: '2026-12-10'
description: Blue Voice provides a CJIS‑compliant artificial intelligence platform designed for public safety agencies. It delivers instant, accurate legal, policy, and community resource information to help responders make informed decisions. The service emphasizes safe AI integration, compliance with law enforcement standards, and real‑time access to critical data, supporting agencies in improving public safety outcomes.
image: https://bluevoice.io/wp-content/uploads/2025/09/meta_fb.jpg
layout: provider
modified: '2026-12-10'
name: Blue Voice
nav: Providers
network: true
overview: 'Blue Voice is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Public Safety, CJIS, and Compliance.


  Blue Voice''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.29
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 8.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Blue Voice Domain Security
  slug: blue-voice-domain-security
  summary_line: TLSv1.3 · DMARC
slug: blue-voice
tags:
- Company
- Artificial Intelligence
- Public Safety
- CJIS
- Compliance
website: https://bluevoice.io/
---
