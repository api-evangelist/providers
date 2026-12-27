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
  href: https://artifacts.apis.io/maxiq/llms/maxiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maxiq-llms.txt
- group: other
  href: https://artifacts.apis.io/maxiq/hosts/maxiq-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maxiq-hosts.yml
- group: auth
  href: https://artifacts.apis.io/maxiq/security/maxiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maxiq.net/
coverage:
  checked: '2026-12-15'
  detail: MaxIQ's website provides no public API documentation or developer portal.
  evidence:
  - status: 200
    url: https://maxiq.net/
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: MaxIQ provides smart solutions for technical support, offering AI-driven tools and services to streamline customer service operations. The company focuses on automating ticket triage, knowledge base management, and real-time assistance, helping businesses improve response times and reduce support costs. MaxIQ’s platform integrates with existing CRM and helpdesk systems, delivering analytics and customizable workflows for enhanced support efficiency.
image: https://img1.wsimg.com/isteam/getty/2218792706
layout: provider
modified: '2026-12-15'
name: MaxIQ
nav: Providers
network: true
overview: MaxIQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customer Service, Automation, and Software-as-a-Service.
random_paper: 24
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.07
      facet: regulatory
      mean: 15.1
      score: 1.3
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.47
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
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
  previous_composite: 3.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MaxIQ Domain Security
  slug: maxiq-domain-security
  summary_line: TLSv1.3 · HSTS
slug: maxiq
tags:
- Company
- Artificial Intelligence
- Customer Service
- Automation
- Software-as-a-Service
website: https://maxiq.net/
---
