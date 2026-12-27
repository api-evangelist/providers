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
    agent_skills: verified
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
  score: 3.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/ankiweb/vendors/ankiweb-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ankiweb-vendors.yml
- group: agent
  href: https://artifacts.apis.io/ankiweb/llms/ankiweb-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ankiweb-llms.txt
- group: other
  href: https://artifacts.apis.io/ankiweb/a2a/ankiweb-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ankiweb-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ankiweb/well-known/ankiweb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ankiweb-well-known.yml
- group: other
  href: https://artifacts.apis.io/ankiweb/hosts/ankiweb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ankiweb-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ankiweb.net/releases/betas/intro
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ankiweb.net/manual/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ankiweb.net/
- group: auth
  href: https://artifacts.apis.io/ankiweb/security/ankiweb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ankiweb-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ankiweb.net/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.ankiweb.net/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.ankiweb.net/.well-known/skills/index.json
coverage:
  checked: '2026-10-28'
  detail: Docs site returns only a JavaScript shell with no machine‑readable API specifications.
  evidence:
  - status: 200
    url: https://docs.ankiweb.net/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-28'
description: 'AnkiWeb (Ankitects) is a company surfaced via the API Evangelist harvest backlog (source: new-submission) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-28'
name: AnkiWeb (Ankitects)
nav: Providers
network: true
overview: 'AnkiWeb (Ankitects) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  AnkiWeb (Ankitects)''s developer surface includes changelog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 10.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 15.0
    catalog_earned_first_party: 0.0
    catalog_gap: 100.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 33.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ankiweb/ankiweb-2026-11-03T120843.png
security:
- kind: domain-security
  name: AnkiWeb (Ankitects) Domain Security
  slug: ankiweb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ankiweb
tags:
- Company
website: https://ankiweb.net/
---
