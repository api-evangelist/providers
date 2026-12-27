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
  band: agent-aware
  dimensions:
    agent_card: conformant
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/upravio-com/llms/upravio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upravio-com-llms.txt
- group: other
  href: https://artifacts.apis.io/upravio-com/a2a/upravio-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/upravio-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/upravio-com/well-known/upravio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/upravio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/upravio-com/hosts/upravio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/upravio-com-hosts.yml
- group: start
  title: ''
  type: Login
  url: https://app.upravio.com/login
- group: auth
  href: https://artifacts.apis.io/upravio-com/security/upravio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upravio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://upravio.com/
coverage:
  checked: '2026-11-27'
  detail: The provider's website provides no public API documentation or developer program.
  evidence:
  - status: 200
    url: https://upravio.com/
  reason: no-developer-program
  state: none
created: '2026-11-27'
description: Upravio provides software for businesses, municipalities, and public institutions to manage contracts, deadlines, and responsibilities. The platform offers AI-powered document processing, email summaries, and verifiable evidence, helping teams track obligations, payments, and compliance with standards like ISO 9001, 27001, and 37301. It supports both private enterprises and the public sector, delivering customizable workflows, secure storage, and automated reminders.
image: https://upravio.com/assets/og-upravio.png
layout: provider
modified: '2026-11-27'
name: Upravio
nav: Providers
network: true
overview: Upravio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software, Contracts, Artificial Intelligence, and Municipal.
random_paper: 18
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 13.3
      score: 2.1
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.98
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Upravio Domain Security
  slug: upravio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upravio-com
tags:
- Company
- Software
- Contracts
- Artificial Intelligence
- Municipal
website: https://upravio.com/
---
