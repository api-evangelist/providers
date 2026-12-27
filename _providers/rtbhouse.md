---
access_model:
  confidence: high
  label: Enterprise · Requires approval
  onboarding: approval
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: RTB House Agentic Access
  operation_count: 23
  slug: rtbhouse-agentic-access
  summary_line: 23 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.panel.rtbhouse.com/v5
  baseurl_source: declared
  description: The Advertisers API from RTB House — 12 operation(s) for advertisers.
  name: RTB House Advertisers API
  slug: rtbhouse-advertisers-api
- baseURL: https://api.panel.rtbhouse.com/v5
  baseurl_source: declared
  description: The Dev API from RTB House — 1 operation(s) for dev.
  name: RTB House Dev API
  slug: rtbhouse-dev-api
- baseURL: https://api.panel.rtbhouse.com/v5
  baseurl_source: declared
  description: The Statistics API from RTB House — 8 operation(s) for statistics.
  name: RTB House Statistics API
  slug: rtbhouse-statistics-api
- baseURL: https://api.panel.rtbhouse.com/v5
  baseurl_source: declared
  description: The Tokens API from RTB House — 1 operation(s) for tokens.
  name: RTB House Tokens API
  slug: rtbhouse-tokens-api
- baseURL: https://api.panel.rtbhouse.com/v5
  baseurl_source: declared
  description: The User API from RTB House — 1 operation(s) for user.
  name: RTB House User API
  slug: rtbhouse-user-api
artifact_total: 25
collections:
- collection_type: open
  name: Client's panel API docs Advertisers API
  slug: open-rtbhouse-advertisers-api
- collection_type: open
  name: Client's panel API docs Advertisers Dev API
  slug: open-rtbhouse-dev-api
- collection_type: open
  name: Client's panel API docs Advertisers Statistics API
  slug: open-rtbhouse-statistics-api
- collection_type: open
  name: Client's panel API docs Advertisers Tokens API
  slug: open-rtbhouse-tokens-api
- collection_type: open
  name: Client's panel API docs Advertisers User API
  slug: open-rtbhouse-user-api
common:
- group: other
  href: https://artifacts.apis.io/rtbhouse/capabilities/rtbhouse-capability-edges.yml
  title: RTB House Business Capability Map
  type: CapabilityMap
  url: capabilities/rtbhouse-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rtbhouse/agentic-access/rtbhouse-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rtbhouse-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/rtbhouse/security/rtbhouse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rtbhouse-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rtbhouse/authentication/rtbhouse-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rtbhouse-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.rtbhouse.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.panel.rtbhouse.com/api/docs
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/rtbhouse-apps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rtb-house
- group: company
  title: ''
  type: Blog
  url: https://www.rtbhouse.com/blog
- group: other
  title: ''
  type: X
  url: https://twitter.com/rtbhouse
- group: docs
  title: ''
  type: APIReference
  url: https://api.panel.rtbhouse.com/api/redoc
- group: operate
  title: ''
  type: Support
  url: https://www.rtbhouse.com/contact
- group: start
  title: ''
  type: Login
  url: https://panel.rtbhouse.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rtbhouse.com/privacy-center/web-privacy-policy
- group: commercial
  href: https://artifacts.apis.io/rtbhouse/plans/rtbhouse-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rtbhouse-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/rtbhouse/rate-limits/rtbhouse-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rtbhouse-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/rtbhouse/finops/rtbhouse-finops.yml
  title: ''
  type: FinOps
  url: finops/rtbhouse-finops.yml
- group: build
  href: https://artifacts.apis.io/rtbhouse/packages/rtbhouse-packages.yml
  title: ''
  type: Packages
  url: packages/rtbhouse-packages.yml
- group: build
  href: https://artifacts.apis.io/rtbhouse/packages/rtbhouse-packages.yml
  title: ''
  type: SDKs
  url: packages/rtbhouse-packages.yml
- group: build
  href: https://artifacts.apis.io/rtbhouse/cli/rtbhouse-cli.yml
  title: ''
  type: CLI
  url: cli/rtbhouse-cli.yml
- group: agent
  href: https://artifacts.apis.io/rtbhouse/llms/rtbhouse-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rtbhouse-llms.txt
- group: design
  href: https://artifacts.apis.io/rtbhouse/conventions/rtbhouse-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rtbhouse-conventions.yml
- group: design
  href: https://artifacts.apis.io/rtbhouse/errors/rtbhouse-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rtbhouse-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rtbhouse/lifecycle/rtbhouse-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rtbhouse-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/rtbhouse/changelog/rtbhouse-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rtbhouse-changelog.yml
- group: design
  href: https://artifacts.apis.io/rtbhouse/data-model/rtbhouse-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rtbhouse-data-model.yml
- group: design
  href: https://artifacts.apis.io/rtbhouse/conformance/rtbhouse-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rtbhouse-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rtbhouse/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/rtbhouse/privacy/rtbhouse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rtbhouse-privacy-policy.yml
created: '2026-06-13'
description: RTB House is a next-generation performance demand-side platform (DSP) that uses proprietary deep learning algorithms to power retargeting and programmatic advertising campaigns. The platform provides a REST API for managing advertisers, campaigns, product feeds, audiences, RTB creatives, conversions, and accessing detailed performance analytics. RTB House operates in 90+ markets and serves thousands of leading brands worldwide.
examples:
- key_count: 2
  name: RTB House Advertiser Example
  slug: rtbhouse-advertiser-example
- key_count: 2
  name: RTB House Rtb Stats Example
  slug: rtbhouse-rtb-stats-example
finops:
- has_sources: true
  method: derived
  name: RTB House Finops
  primary_unit: ''
  service_category: ''
  slug: rtbhouse-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rtbhouse.png
json_schemas:
- name: Advertiser
  property_count: 12
  slug: rtbhouse-advertiser
jsonld:
- class_count: 11
  name: Rtbhouse Context
  property_count: 57
  slug: rtbhouse-context
layout: provider
modified: '2026-08-13'
name: RTB House
nav: Providers
network: true
overview: 'RTB House publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Advertisers API, Dev API, Statistics API, and 2 more. Tagged areas include Advertising, Retargeting, Programmatic, DSP, and Deep Learning.


  The RTB House catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  RTB House''s developer surface includes authentication, documentation, engineering blog, API reference, support, CLI, changelog, and 22 more developer resources.'
plans:
- name: RTB House Plans Pricing
  plan_count: 1
  slug: rtbhouse-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: RTB House Rate Limits
  slug: rtbhouse-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: RTB House — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: rtbhouse-jsonschema-spectral-rules
score:
  band: developing
  composite: 43.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.12
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.3
    catalog_earned_first_party: 8.0
    catalog_gap: 55.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 14.4
    contract_quality: 54.0
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 43.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/rtbhouse/rtbhouse-2026-06-20T193241.png
security:
- kind: authentication
  name: RTB House Authentication
  slug: rtbhouse-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: RTB House Domain Security
  slug: rtbhouse-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Authenticate against the RTB House Client Panel API and keep the token alive
  slug: rtbhouse-authenticate-and-rotate-token
  url: https://artifacts.apis.io/rtbhouse/skills/rtbhouse-authenticate-and-rotate-token.md
- name: Inspect and control RTB House campaigns, creatives and the product offer catalog
  slug: rtbhouse-manage-campaign-and-offer-catalog
  url: https://artifacts.apis.io/rtbhouse/skills/rtbhouse-manage-campaign-and-offer-catalog.md
- name: Pull RTB House campaign performance statistics
  slug: rtbhouse-pull-campaign-performance
  url: https://artifacts.apis.io/rtbhouse/skills/rtbhouse-pull-campaign-performance.md
- name: Reconcile RTB House conversions against billing
  slug: rtbhouse-reconcile-conversions-and-billing
  url: https://artifacts.apis.io/rtbhouse/skills/rtbhouse-reconcile-conversions-and-billing.md
slug: rtbhouse
tags:
- Advertising
- Retargeting
- Programmatic
- DSP
- Deep Learning
- RTB
- Performance Marketing
website: https://www.rtbhouse.com
---
