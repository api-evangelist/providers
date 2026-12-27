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
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing packages, agents and policies as documented
  name: PackageMaze API
  slug: packagemaze-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/packagemaze-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/packagemaze-com/llms/packagemaze-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/packagemaze-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/packagemaze-com/well-known/packagemaze-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/packagemaze-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/packagemaze-com/hosts/packagemaze-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/packagemaze-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/packagemaze-com/vendors/packagemaze-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/packagemaze-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.packagemaze.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/packagemaze
- group: auth
  href: https://artifacts.apis.io/packagemaze-com/security/packagemaze-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/packagemaze-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://packagemaze.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.packagemaze.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.packagemaze.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.packagemaze.com/
coverage:
  detail: Docs are served as markdown files but the API spec endpoints return 404, and no OpenAPI spec is published.
  evidence:
  - status: 404
    url: https://api.packagemaze.com/openapi.json
  - status: 200
    url: https://www.packagemaze.com/docs/agent-quickstart/index.md
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-20'
description: PackageMaze provides a unified feed for managing private and public software packages across npm, PyPI and other registries. It lets teams set policies, control access, and track package versions through a single URL. Users can connect agents, configure rules, and integrate with CI/CD pipelines. The platform offers a web UI, API, and CLI to manage feeds, enforce licensing, and ensure compliance across development workflows.
image: https://www.packagemaze.com/packagemaze-logo-256.png
layout: provider
modified: '2026-11-20'
name: PackageMaze
nav: Providers
network: true
overview: 'PackageMaze is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Package Management, DevOps, CI/CD, Policy, and Open Source.


  PackageMaze''s developer surface includes documentation, pricing, and 10 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 16.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 24.9
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.8
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PackageMaze Domain Security
  slug: packagemaze-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: packagemaze-com
tags:
- Package Management
- DevOps
- CI/CD
- Policy
- Open Source
- Company
website: https://packagemaze.com/
---
