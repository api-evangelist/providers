---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    cli: half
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
  score: 2.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/trytentra-com/plans/trytentra-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trytentra-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/trytentra-com/cli/trytentra-com-cli.yml
  title: ''
  type: CLI
  url: cli/trytentra-com-cli.yml
- group: agent
  href: https://artifacts.apis.io/trytentra-com/llms/trytentra-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trytentra-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trytentra-com/well-known/trytentra-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trytentra-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trytentra-com/hosts/trytentra-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trytentra-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/trytentra-com/packages/trytentra-com-packages.yml
  title: ''
  type: SDKs
  url: packages/trytentra-com-packages.yml
- group: build
  href: https://artifacts.apis.io/trytentra-com/packages/trytentra-com-packages.yml
  title: ''
  type: Packages
  url: packages/trytentra-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://trytentra.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://trytentra.com/docs/setup
- group: auth
  href: https://artifacts.apis.io/trytentra-com/security/trytentra-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trytentra-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trytentra.com/
- group: docs
  title: ''
  type: Documentation
  url: https://trytentra.com/docs
- group: company
  title: ''
  type: Blog
  url: https://trytentra.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://trytentra.com/pricing
coverage:
  checked: '2026-11-27'
  detail: Documentation pages are rendered HTML with no machine‑readable OpenAPI or other contract discovered.
  evidence:
  - status: 200
    url: https://trytentra.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Tentra is an AI‑native architecture platform designed for engineering teams. It lets users describe a system in natural language and automatically generates interactive diagrams, code scaffolds for 14 frameworks, and drift‑detection to keep architecture in sync with code. The platform includes a code‑graph, quality linting, and a collaborative canvas, all available in a free beta without requiring API keys or credit cards.
image: https://trytentra.com/og-image.png
layout: provider
modified: '2026-11-27'
name: Tentra
nav: Providers
network: true
overview: 'Tentra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Architecture, Engineering, Diagramming, and Code Generation.


  Tentra''s developer surface includes CLI, getting-started guide, documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Tentra Plans Pricing
  plan_count: 3
  slug: trytentra-com-plans-pricing
random_paper: 9
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 22.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.43
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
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
  name: Tentra Domain Security
  slug: trytentra-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trytentra-com
tags:
- Artificial Intelligence
- Architecture
- Engineering
- Diagramming
- Code Generation
website: https://trytentra.com/
---
