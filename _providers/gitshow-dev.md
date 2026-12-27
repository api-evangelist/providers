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
    agent_card: flavored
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gitshow-dev/llms/gitshow-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitshow-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/gitshow-dev/a2a/gitshow-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gitshow-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/gitshow-dev/well-known/gitshow-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gitshow-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/gitshow-dev/hosts/gitshow-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gitshow-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/gitshow-dev/vendors/gitshow-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gitshow-dev-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gitshow-dev/security/gitshow-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitshow-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gitshow.dev/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gitshow.dev/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-10'
  detail: The documentation site is a JavaScript‑rendered Next.js application with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://gitshow.dev/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GitShow is a free, open source tool that transforms any public GitHub profile or repository into a beautiful developer portfolio and open source showroom. It provides npm download statistics, smart repo categorization, contribution insights, tech‑stack visualizations, dynamic social cards, and more, all without signup or configuration.
image: https://gitshow.dev/api/og
layout: provider
modified: '2026-11-10'
name: GitShow
nav: Providers
network: true
overview: GitShow is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Developer Tools, Open Source, Portfolio, GitHub, and Free.
random_paper: 17
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 6.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.54
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 6.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gitshow-dev/gitshow-dev-2026-12-08T212422.png
security:
- kind: domain-security
  name: GitShow Domain Security
  slug: gitshow-dev-domain-security
  summary_line: TLSv1.3
slug: gitshow-dev
tags:
- Developer Tools
- Open Source
- Portfolio
- GitHub
- Free
website: https://gitshow.dev/
---
