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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: three_quarters
    consent_identity: signal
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
  score: 7.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Nitro API control plane by ChilliCream: GraphQL IDE, schema/client registries, Fusion gateway management, telemetry and MCP feature collections. Operated through the Nitro CLI; no public HTTP API refe'
  name: Nitro
  slug: nitro
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/chillicream/plans/chillicream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chillicream-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/chillicream/cli/chillicream-cli.yml
  title: ''
  type: CLI
  url: cli/chillicream-cli.yml
- group: operate
  href: https://artifacts.apis.io/chillicream/changelog/chillicream-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chillicream-changelog.yml
- group: agent
  href: https://artifacts.apis.io/chillicream/llms/chillicream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chillicream-llms.txt
- group: other
  href: https://artifacts.apis.io/chillicream/hosts/chillicream-hosts.yml
  title: ''
  type: Hosts
  url: hosts/chillicream-hosts.yml
- group: other
  href: https://artifacts.apis.io/chillicream/vendors/chillicream-vendors.yml
  title: ''
  type: Vendors
  url: vendors/chillicream-vendors.yml
- group: build
  href: https://artifacts.apis.io/chillicream/packages/chillicream-packages.yml
  title: ''
  type: SDKs
  url: packages/chillicream-packages.yml
- group: build
  href: https://artifacts.apis.io/chillicream/packages/chillicream-packages.yml
  title: ''
  type: Packages
  url: packages/chillicream-packages.yml
- group: auth
  href: https://artifacts.apis.io/chillicream/security/chillicream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chillicream-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chillicream.com/
- group: docs
  title: ''
  type: Documentation
  url: https://chillicream.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.chillicream.com/
- group: docs
  title: ''
  type: APIReference
  url: https://chillicream.com/docs/skills/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://chillicream.com/docs/fusion/getting-started
- group: company
  title: ''
  type: Blog
  url: https://chillicream.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ChilliCream
- group: commercial
  title: ''
  type: Pricing
  url: https://chillicream.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://chillicream.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chillicream.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chillicream.com/legal/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://nitro.chillicream.com/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://chillicream.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chillicream/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/chillicream/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://chillicream.com/.well-known/agent-skills/index.json
created: '2026-11-24'
description: ChilliCream is a Swiss GraphQL platform company behind the open-source Hot Chocolate GraphQL server for .NET, the Strawberry Shake .NET client and the Fusion federation router, plus Nitro, a hosted API control plane (GraphQL IDE, schema and client registries, telemetry, MCP feature collections) priced from a free tier to self-hosted. It publishes no public HTTP API of its own; Nitro is driven through the Nitro CLI and NuGet/npm packages.
image: https://chillicream.com/opengraph-image?333cac3b21948d8d
layout: provider
modified: '2026-11-24'
name: ChilliCream
nav: Providers
network: true
overview: 'ChilliCream is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GraphQL, .NET, API Federation, and Developer Tools.


  ChilliCream''s developer surface includes CLI, changelog, documentation, API reference, getting-started guide, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: ChilliCream Plans Pricing
  plan_count: 4
  slug: chillicream-plans-pricing
random_paper: 29
score:
  band: thin
  composite: 34.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 35.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.48
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 66.7
    discoverability: 73.2
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - switzerland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chillicream/chillicream-2026-12-08T195935.png
security:
- kind: domain-security
  name: ChilliCream Domain Security
  slug: chillicream-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: chillicream
tags:
- Company
- GraphQL
- .NET
- API Federation
- Developer Tools
- Observability
- Open Source
website: https://chillicream.com/
---
