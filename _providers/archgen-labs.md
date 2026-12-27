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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/archgen-labs/llms/archgen-labs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archgen-labs-llms.txt
- group: other
  href: https://artifacts.apis.io/archgen-labs/hosts/archgen-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/archgen-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/archgen-labs/vendors/archgen-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/archgen-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/archgen-labs/security/archgen-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archgen-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://archgenlabs.com/
- group: company
  title: ''
  type: Blog
  url: https://archgenlabs.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/archgen-ai
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/archgen-ai
- group: other
  title: ''
  type: X
  url: https://x.com/archgen_
created: '2026-12-09'
description: Archgen Labs (also written Archgen) is a Y Combinator-backed company building an AI agent for chip physical design, from a single die to a 3D stack. The agent works inside a team's existing EDA flow, reads timing reports, DRC results, congestion maps and run logs, finds the root cause of a failing block, patches flow files such as floorplan.tcl and constraints.sdc, reruns, and carries what worked over to the next block. The company also publishes LayerTherm, a thermal analysis tool for 3D ICs. No public API or developer documentation is published on archgenlabs.com.
image: https://archgenlabs.com/assets/social/og-1200x630.png
layout: provider
modified: '2026-12-09'
name: Archgen Labs
nav: Providers
network: true
overview: 'Archgen Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Semiconductors, and Chip Design.


  Archgen Labs'' developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Archgen Labs Plans Pricing
  plan_count: 0
  slug: archgen-labs-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Archgen Labs Rate Limits
  slug: archgen-labs-rate-limits
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.88
      facet: regulatory
      mean: 15.1
      score: 2.6
      weight: 0.15
    base: 6.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 4.8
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
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Archgen Labs Domain Security
  slug: archgen-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: archgen-labs
tags:
- Company
- Artificial Intelligence
- AI Agents
- Semiconductors
- Chip Design
- EDA
- Physical Design
- 3D ICs
website: https://archgenlabs.com/
---
