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
    agent_skills: partial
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
  score: 1.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/enclave402-com/llms/enclave402-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enclave402-com-llms.txt
- group: other
  href: https://artifacts.apis.io/enclave402-com/hosts/enclave402-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enclave402-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/enclave402-com/vendors/enclave402-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enclave402-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/enclave402
- group: auth
  href: https://artifacts.apis.io/enclave402-com/security/enclave402-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enclave402-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enclave402.com/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/enclave402/antidote-kit-starter
coverage:
  checked: '2026-11-07'
  detail: Enclave402 is a personal studio and does not offer a public API.
  evidence:
  - status: 200
    url: https://enclave402.com/
  reason: not-a-software-company
  state: none
created: '2026-11-06'
description: Enclave402 is the personal studio of Oliver Haughton (Coach Hype), offering AI‑assisted coding tools, the Rel8r attachment coach, ADHD coaching, and open‑source utilities. The site provides a pocket attachment coach, illustrated graphic novel, and resources to help high‑achieving adults understand their brains, manage ADHD/AuDHD, and build strengths‑based lives.
layout: provider
modified: '2026-11-06'
name: Enclave402
nav: Providers
network: true
overview: Enclave402 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Coaching, Productivity, and Mental Health.
random_paper: 8
score:
  band: minimal
  composite: 5.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 12.1
      score: 0.8
      weight: 0.15
    base: 7.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 0.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Enclave402 Domain Security
  slug: enclave402-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: enclave402-com
tags:
- Company
- Artificial Intelligence
- Coaching
- Productivity
- Mental Health
- Tools
website: https://enclave402.com/
---
