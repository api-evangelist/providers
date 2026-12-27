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
api_count: 1
apis:
- description: Kradle provides a benchmark platform with leaderboards and methodology; no public machine‑readable API spec was found.
  name: Kradle API
  slug: kradle-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/kradle/conformance/kradle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kradle-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kradle/llms/kradle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kradle-llms.txt
- group: other
  href: https://artifacts.apis.io/kradle/hosts/kradle-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/kradle-hosts.yml
- group: other
  href: https://artifacts.apis.io/kradle/vendors/kradle-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/kradle-vendors.yml
- group: build
  href: https://artifacts.apis.io/kradle/packages/kradle-packages.yml
  title: ''
  type: SDKs
  url: packages/kradle-packages.yml
- group: build
  href: https://artifacts.apis.io/kradle/packages/kradle-packages.yml
  title: ''
  type: Packages
  url: packages/kradle-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vikrum
- group: company
  title: ''
  type: Blog
  url: https://blog.kradle.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev-www.kradle.ai/bench/methodology
- group: docs
  title: ''
  type: Documentation
  url: https://dev.kradle.ai/
- group: auth
  href: https://artifacts.apis.io/kradle/security/kradle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kradle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kradle.ai/
coverage:
  checked: '2026-12-20'
  detail: Docs are publicly accessible but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec could be retrieved.
  evidence:
  - status: 404
    url: https://api.kradle.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Kradle builds KradleBench, a multi‑agent AI benchmark that runs in Minecraft, evaluating frontier models across collaboration, economy, conflict, logic and creativity dimensions. The platform provides leaderboards, methodology, and research insights, aiming to steer AI development toward beneficial outcomes. Founded by AI veterans from Google, Meta and Firebase, Kradle offers an open benchmark, community‑driven evaluations, and a public roadmap for AI safety and alignment.
image: https://www.kradle.ai/bench/opengraph-image?a76aa8776c83a0ee
layout: provider
modified: '2026-12-20'
name: Kradle
nav: Providers
network: true
overview: 'Kradle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Benchmarks, AI Evaluation, Multi-Agent, Minecraft, and Frontier Models.


  Kradle''s developer surface includes engineering blog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 15.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.05
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Kradle Domain Security
  slug: kradle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kradle
tags:
- Benchmarks
- AI Evaluation
- Multi-Agent
- Minecraft
- Frontier Models
- Collaboration
- Economy
- Logic
website: https://kradle.ai/
---
