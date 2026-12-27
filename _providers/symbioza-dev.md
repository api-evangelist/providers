---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/symbioza-dev/plans/symbioza-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/symbioza-dev-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/symbioza-dev/llms/symbioza-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/symbioza-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/symbioza-dev/hosts/symbioza-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/symbioza-dev-hosts.yml
- group: auth
  href: https://artifacts.apis.io/symbioza-dev/security/symbioza-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/symbioza-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://symbioza.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://symbioza.dev/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://symbioza.dev/getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/symbioza
- group: start
  title: ''
  type: Login
  url: https://symbioza.dev/login
- group: commercial
  title: ''
  type: Pricing
  url: https://symbioza.dev/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://symbioza.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://symbioza.dev/terms
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found after probing known hosts.
  evidence:
  - status: 0
    url: https://api.symbioza.dev/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Symbioza provides a containerized GPU compute service for AI agents, enabling them to run training, evaluation, or inference jobs on rented cloud machines under a configurable dollar ceiling. Users submit an image, command, and budget via an MCP connector; Symbioza provisions appropriate compute, executes the workload, and returns output artifacts along with billing details. The platform abstracts away infrastructure management, offering a simple API for job submission, monitoring, and result retrieval, while handling recovery policies and cost controls.
image: https://symbioza.dev/brand/symbioza-og-1200x630.png
layout: provider
modified: '2026-11-26'
name: Symbioza
nav: Providers
network: true
overview: 'Symbioza is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Compute, GPU, Cloud, and Agents.


  Symbioza''s developer surface includes documentation, getting-started guide, pricing, and 9 more developer resources.'
plans:
- name: Symbioza Plans Pricing
  plan_count: 1
  slug: symbioza-dev-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 20.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.07
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 20.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Symbioza Domain Security
  slug: symbioza-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: symbioza-dev
tags:
- Artificial Intelligence
- Compute
- GPU
- Cloud
- Agents
website: https://symbioza.dev/
---
