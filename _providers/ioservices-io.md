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
api_count: 1
apis:
- description: IO Services provides a developer portal with tools and documentation for their custom software and AI services.
  name: IO Services API
  slug: io-services-api
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/ioservices-io/cli/ioservices-io-cli.yml
  title: ''
  type: CLI
  url: cli/ioservices-io-cli.yml
- group: agent
  href: https://artifacts.apis.io/ioservices-io/llms/ioservices-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ioservices-io-llms.txt
- group: other
  href: https://artifacts.apis.io/ioservices-io/hosts/ioservices-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ioservices-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ioservices-io/vendors/ioservices-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ioservices-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ioservices.io/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/IOServicesLabs
- group: auth
  href: https://artifacts.apis.io/ioservices-io/security/ioservices-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ioservices-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ioservices.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ioservices.io/about
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ioservices.io/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://www.ioservices.io/ai-training
- group: other
  title: ''
  type: Solutions
  url: https://www.ioservices.io/solutions
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ioservices.io/compare
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://api.ioservices.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: IO Services provides deterministic engineering solutions, offering custom software, AI training, and specialized platforms for document processing, real estate management, and financial applications. Their services emphasize reliable, efficient systems with a focus on reproducible outcomes, catering to enterprises needing bespoke, production‑grade solutions across multiple industries.
layout: provider
modified: '2026-11-12'
name: IO Services
nav: Providers
network: true
overview: 'IO Services is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, Artificial Intelligence, Custom Software, Real Estate, and Finance.


  IO Services'' developer surface includes CLI, documentation, getting-started guide, pricing, and 9 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 16.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 62.5
    operational_transparency: 4.8
  previous_composite: 14.5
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
  name: IO Services Domain Security
  slug: ioservices-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: ioservices-io
tags:
- Engineering
- Artificial Intelligence
- Custom Software
- Real Estate
- Finance
website: https://ioservices.io/
---
