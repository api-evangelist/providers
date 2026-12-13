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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.9
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: API for Uttera AI services (no public documentation or machine-readable spec found).
  name: Uttera AI API
  slug: uttera-ai-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/uttera-ai/hosts/uttera-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uttera-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/uttera-ai/packages/uttera-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/uttera-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/uttera-ai/packages/uttera-ai-packages.yml
  title: ''
  type: Packages
  url: packages/uttera-ai-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/uttera
- group: auth
  href: https://artifacts.apis.io/uttera-ai/security/uttera-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uttera-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uttera.ai/
- group: agent
  title: ''
  type: AgentSkills
  url: https://github.com/uttera/uttera-examples
coverage:
  checked: '2026-10-31'
  detail: The provider's API host redirects without exposing documentation or a machine-readable specification.
  evidence:
  - status: 302
    url: https://api.uttera.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: 'uttera-ai is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-31'
name: uttera-ai
nav: Providers
network: true
overview: uttera-ai is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 12
score:
  band: minimal
  composite: 6.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.2
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.2
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 13.3
    discoverability: 51.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: uttera-ai Domain Security
  slug: uttera-ai-domain-security
  summary_line: DNSSEC · DMARC
slug: uttera-ai
tags:
- Company
website: https://uttera.ai/
---
