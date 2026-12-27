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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Userflow REST API allows back-end applications to synchronize user data, track events, and manage groups or companies within the Userflow platform. It provides endpoints for creating, updating, an
  name: Userflow REST API
  slug: userflow-rest-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/userflow/security/userflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/userflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.userflow.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.userflow.com/docs/dev
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/userflow
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/userflow
- group: company
  title: ''
  type: Blog
  url: https://www.userflow.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.userflow.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.userflow.com
- group: other
  title: ''
  type: X
  url: https://twitter.com/getuserflow
- group: commercial
  href: https://artifacts.apis.io/userflow/plans/userflow-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/userflow-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/userflow/rate-limits/userflow-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/userflow-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/userflow/finops/userflow-finops.yml
  title: ''
  type: FinOps
  url: finops/userflow-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/userflow/ai-skills-library
created: '2026-06-13'
description: Userflow is a product onboarding and adoption platform that enables product teams to build in-app guided flows, checklists, announcements, and NPS surveys without requiring engineering resources. The platform provides a REST API for managing users, tracking events, and organizing users into groups or companies from a back-end application. Userflow supports data synchronization via API keys with Bearer token authentication, allowing real-time user attribute updates and event tracking to power personalized onboarding experiences. The platform targets SaaS companies seeking to improve activation rates, feature adoption, and overall user retention through guided in-app engagement.
finops:
- has_sources: false
  method: generated
  name: Userflow Finops
  primary_unit: ''
  service_category: ''
  slug: userflow-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/userflow.png
jsonld:
- class_count: 0
  name: Userflow Context
  property_count: 19
  slug: userflow-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.userflow.com over HTTP.
  name: Userflow MCP Server
  slug: userflow
modified: '2026-06-13'
name: Userflow
nav: Providers
network: true
overview: 'Userflow is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include User Onboarding, Product Adoption, In-App Guides, Checklists, and Announcements.


  The Userflow catalog on APIs.io includes 1 JSON-LD context.


  Userflow''s developer surface includes documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: Userflow Plans Pricing
  plan_count: 3
  slug: userflow-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Userflow Rate Limits
  slug: userflow-rate-limits
score:
  band: emerging
  composite: 26.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 27.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.1
  coverage:
    artifact_dirs: 12
    catalog_earned: 50.0
    catalog_earned_first_party: 0.0
    catalog_gap: 65.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 41.3
    developer_ergonomics: 17.9
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 26.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/userflow/userflow-2026-06-20T200712.png
security:
- kind: domain-security
  name: Userflow Domain Security
  slug: userflow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: userflow
tags:
- User Onboarding
- Product Adoption
- In-App Guides
- Checklists
- Announcements
- NPS Surveys
- User Flows
- Software-as-a-Service
- Product-Led Growth
website: https://www.userflow.com
---
