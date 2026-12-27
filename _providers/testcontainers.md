---
access_model:
  confidence: low
  label: Freemium (free trial)
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Testcontainers Cloud Agent API enables CI/CD pipelines and desktop environments to allocate hosted Docker container workers in the cloud. Authentication is performed via TC_CLOUD_TOKEN service acc
  name: Testcontainers Cloud Agent API
  slug: cloud-agent-api
- description: A family of open-source libraries providing a programmatic API for spinning up and tearing down Docker containers in automated tests. Implementations exist for Java, Go, .NET, Node.js, Python, Rust, H
  name: Testcontainers Open-Source Libraries
  slug: open-source-libraries
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/testcontainers/security/testcontainers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testcontainers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://testcontainers.com/
- group: docs
  title: ''
  type: Documentation
  url: https://testcontainers.com/cloud/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://testcontainers.com/getting-started/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/testcontainers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/atomicjar
- group: company
  title: ''
  type: Blog
  url: https://atomicjar.com/category/testcontainers/
- group: company
  title: ''
  type: Newsletter
  url: https://newsletter.testcontainers.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://testcontainers.com/cloud/pricing/
- group: other
  title: ''
  type: X
  url: https://x.com/testcontainers
- group: operate
  title: ''
  type: Slack
  url: https://slack.testcontainers.org/
- group: commercial
  href: https://artifacts.apis.io/testcontainers/plans/testcontainers-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testcontainers-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/testcontainers/rate-limits/testcontainers-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/testcontainers-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/testcontainers/finops/testcontainers-finops.yml
  title: ''
  type: FinOps
  url: finops/testcontainers-finops.yml
- group: company
  href: https://artifacts.apis.io/testcontainers/blogs/blogs.json
  title: ''
  type: BlogFeed
  url: blogs/blogs.json
- group: design
  href: https://artifacts.apis.io/testcontainers/json-ld/testcontainers-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/testcontainers-context.jsonld
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/testcontainers/claude-skills
created: '2026-06-12'
description: Testcontainers is an open-source library ecosystem that provides throwaway, lightweight Docker container instances for integration testing across more than a dozen programming languages including Java, Go, .NET, Node.js, and Python. Developers define real test dependencies — databases, message brokers, browsers — as code rather than relying on mocks or shared environments. Testcontainers Cloud extends the library to a hosted container runtime service that runs container-backed tests in the cloud, eliminating the need for a local Docker daemon and enabling parallel execution in CI/CD pipelines. The platform authenticates via a TC_CLOUD_TOKEN environment variable or service account token, and usage is metered in Worker Minutes bundled with Docker Pro, Team, and Business subscriptions.
finops:
- has_sources: true
  method: generated
  name: Testcontainers Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: testcontainers-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/testcontainers.png
jsonld:
- class_count: 10
  name: Testcontainers Context
  property_count: 8
  slug: testcontainers-context
layout: provider
modified: '2026-06-12'
name: Testcontainers
nav: Providers
network: true
overview: 'Testcontainers is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Testing, Integration Testing, Docker, Containers, and CI/CD.


  The Testcontainers catalog on APIs.io includes 1 JSON-LD context.


  Testcontainers'' developer surface includes documentation, getting-started guide, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Testcontainers Plans Pricing
  plan_count: 5
  slug: testcontainers-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 6
  name: Testcontainers Rate Limits
  slug: testcontainers-rate-limits
score:
  band: emerging
  composite: 19.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 20.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 51.0
    catalog_earned_first_party: 0.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 12.7
    developer_ergonomics: 31.9
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 19.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/testcontainers/testcontainers-2026-06-20T195150.png
security:
- kind: domain-security
  name: Testcontainers Domain Security
  slug: testcontainers-domain-security
  summary_line: TLSv1.3 · HSTS
slug: testcontainers
tags:
- Testing
- Integration Testing
- Docker
- Containers
- CI/CD
- Developer Tools
website: https://testcontainers.com/
---
