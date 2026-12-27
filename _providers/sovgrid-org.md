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
  href: https://artifacts.apis.io/sovgrid-org/security/sovgrid-org-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sovgrid-org-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/sovgrid-org/llms/sovgrid-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sovgrid-org-llms.txt
- group: auth
  href: https://artifacts.apis.io/sovgrid-org/well-known/sovgrid-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sovgrid-org-security.txt
- group: agent
  href: https://artifacts.apis.io/sovgrid-org/well-known/sovgrid-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sovgrid-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/sovgrid-org/hosts/sovgrid-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sovgrid-org-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://sovgrid.org/support/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cipherfoxie
- group: auth
  href: https://artifacts.apis.io/sovgrid-org/security/sovgrid-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sovgrid-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sovgrid-org/security/sovgrid-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sovgrid-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sovgrid.org/
- group: company
  title: ''
  type: Blog
  url: https://sovgrid.org/blog/
- group: company
  title: ''
  type: About
  url: https://sovgrid.org/about/
- group: other
  title: ''
  type: Projects
  url: https://sovgrid.org/projects/
- group: other
  title: ''
  type: Agents
  url: https://sovgrid.org/agents/
- group: other
  title: ''
  type: Insights
  url: https://sovgrid.org/insights/
coverage:
  checked: '2026-11-25'
  detail: Sovgrid.org provides AI engineering logs but offers no public API or developer program.
  evidence:
  - status: 200
    url: https://sovgrid.org/
  reason: not-a-software-company
  state: none
created: '2026-11-25'
description: The reference engineering log for sovereign AI on DGX Spark and adjacent hardware. Opinionated, honest, agent-readable. By cipherfox.
image: https://sovgrid.org/brand/og-default.webp
layout: provider
modified: '2026-11-25'
name: Sovereign AI
nav: Providers
network: true
overview: 'Sovereign AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Stack, Self‑Hosted LLM, Inference Engine, and Open Source.


  Sovereign AI''s developer surface includes support, engineering blog, and 13 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 15.1
      score: 15.6
      weight: 0.15
    base: 7.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 37.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sovereign AI Domain Security
  slug: sovgrid-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sovereign AI Vulnerability Disclosure
  slug: sovgrid-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sovgrid-org
tags:
- AI Stack
- Self‑Hosted LLM
- Inference Engine
- Open Source
website: https://sovgrid.org/
---
