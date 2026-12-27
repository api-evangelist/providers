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
    agent_skills: verified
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
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/dragonflydb/dragonfly/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/dragonflydb/dragonfly/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/dragonflydb/dragonfly/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/dragonflydb/dragonfly/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/dragonfly/security/dragonfly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dragonfly-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dragonflydb
- group: company
  title: ''
  type: Website
  url: https://www.dragonflydb.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.dragonflydb.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.dragonflydb.io/docs/getting-started
- group: docs
  title: ''
  type: CommandReference
  url: https://www.dragonflydb.io/docs/category/command-reference
- group: build
  title: ''
  type: Integrations
  url: https://www.dragonflydb.io/docs/integrations
- group: build
  title: ''
  type: SDKs
  url: https://www.dragonflydb.io/docs/development/sdks
- group: other
  title: ''
  type: Cloud
  url: https://www.dragonflydb.io/cloud
- group: commercial
  title: ''
  type: Pricing
  url: https://www.dragonflydb.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.dragonflydb.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dragonflydb
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/dragonflydb/dragonfly
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/HsPjXGVH85
- group: operate
  title: ''
  type: FAQ
  url: https://www.dragonflydb.io/docs/about/faq
- group: commercial
  title: ''
  type: License
  url: https://www.dragonflydb.io/docs/about/license
- group: commercial
  href: https://artifacts.apis.io/dragonfly/data-license/dragonfly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dragonfly-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/dragonflydb/redis-audit-skill
created: '2025-01-01'
description: Dragonfly is a modern in-memory datastore built for performance and scalability, designed as a drop-in replacement for Redis and Memcached with improved efficiency and throughput. Dragonfly uses a multi-threaded, shared-nothing architecture to deliver significantly higher throughput with lower latency than Redis. It is fully compatible with Redis and Memcached APIs, requiring no code changes to migrate existing workloads.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dragonfly.png
layout: provider
modified: '2026-04-28'
name: Dragonfly
nav: Providers
network: true
overview: 'Dragonfly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Cache, Database, In-Memory, Key-Value Store, and Redis.


  Dragonfly''s developer surface includes documentation, getting-started guide, pricing, engineering blog, FAQ, and 17 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 18.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.6
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.2
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 16.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dragonfly/dragonfly-2026-06-20T180217.png
security:
- kind: domain-security
  name: Dragonfly Domain Security
  slug: dragonfly-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: dragonfly
tags:
- Cache
- Database
- In-Memory
- Key-Value Store
- Redis
- Memcached
- Open Source
website: https://www.dragonflydb.io/
---
