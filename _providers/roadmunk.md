---
access_model:
  confidence: low
  label: Paid (free trial)
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  - '{''url'': ''https://roadmunk.com'', ''status'': 308, ''note'': ''declared website redirects to https://www.tempo.io/products/roadmaps — a different registrable domain (roadmunk.com -> tempo.io), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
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
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Roadmunk (Strategic Roadmaps) GraphQL API provides programmatic access to roadmaps, items, milestones, key dates, portfolios, feedback, ideas, customers, contacts, accounts, and user management. T
  name: Roadmunk GraphQL API
  slug: roadmunk-graphql-api
artifact_total: 9
common:
- group: auth
  href: https://artifacts.apis.io/roadmunk/security/roadmunk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/roadmunk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/roadmunk/security/roadmunk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roadmunk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roadmunk.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.tempo.io/roadmaps/latest/getting-started-with-the-strategic-roadmaps-graphq
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/roadmunk
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/roadmunk
- group: company
  title: ''
  type: Blog
  url: https://www.tempo.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.capterra.com/p/145895/Roadmunk/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.roadmunk.com/
- group: other
  title: ''
  type: X
  url: https://x.com/roadmunkapp
- group: commercial
  href: https://artifacts.apis.io/roadmunk/plans/roadmunk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roadmunk-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/roadmunk/rate-limits/roadmunk-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/roadmunk-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/roadmunk/finops/roadmunk-finops.yml
  title: ''
  type: FinOps
  url: finops/roadmunk-finops.yml
created: 2026-06-13
description: Roadmunk (now Strategic Roadmaps by Tempo) is a product roadmapping tool with a GraphQL API for managing roadmaps, items, milestones, swimlanes, feedback, and ideas. The API enables programmatic access to nearly all platform functions across regional gateways covering North America, Europe, and Asia-Pacific, using Bearer token authentication.
finops:
- has_sources: false
  method: generated
  name: Roadmunk Finops
  primary_unit: ''
  service_category: Product Roadmapping / SaaS
  slug: roadmunk-finops
  template: true
graphqls:
- description: Roadmunk (now Strategic Roadmaps by Tempo) provides a GraphQL API for programmatic access to roadmaps, items, milestones, key dates, fields, notifications, users, and account management. The API suppo
  name: Roadmunk GraphQL API
  slug: roadmunk-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roadmunk.png
jsonld:
- class_count: 11
  name: Roadmunk Context
  property_count: 14
  slug: roadmunk-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.tempo.io over HTTP.
  name: Roadmunk MCP Server
  slug: roadmunk
modified: '2026-06-13'
name: Roadmunk
nav: Providers
network: true
overview: 'Roadmunk is listed with 1 API on the [APIs.io](https://apis.io/) network: GraphQL API. Tagged areas include Product Roadmapping, GraphQL, Roadmaps, Project Management, and Product Management.


  The Roadmunk catalog on APIs.io includes 1 JSON-LD context.


  Roadmunk''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Roadmunk Plans Pricing
  plan_count: 4
  slug: roadmunk-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 2
  name: Roadmunk Rate Limits
  slug: roadmunk-rate-limits
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 29.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.39
  coverage:
    artifact_dirs: 11
    catalog_earned: 53.0
    catalog_earned_first_party: 0.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 53.7
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 29.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/roadmunk/roadmunk-2026-06-20T193137.png
security:
- kind: domain-security
  name: Roadmunk Domain Security
  slug: roadmunk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Roadmunk Trust Center
  slug: roadmunk-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, GDPR, CSA STAR
slug: roadmunk
tags:
- Product Roadmapping
- GraphQL
- Roadmaps
- Project Management
- Product Management
- Feedback
- Ideas
- Milestones
- Swimlanes
- Timelines
website: https://roadmunk.com
---
