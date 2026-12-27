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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Command-based REST API for managing Fibery workspace entities, databases, views, files, and automation via a single POST endpoint that accepts batches of commands.
  name: Fibery HTTP API
  slug: fibery-http-api
- description: GraphQL API for querying and mutating Fibery workspace data, with an interactive IDE for schema exploration, and support for filtering, pagination, and nested entity operations.
  name: Fibery GraphQL API
  slug: fibery-graphql-api
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/fibery/security/fibery-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/fibery-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/fibery/security/fibery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fibery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fibery.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.fibery.com
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Fibery-inc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fibery
- group: company
  title: ''
  type: Blog
  url: https://fibery.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://fibery.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.fibery.io
- group: other
  title: ''
  type: X
  url: https://x.com/fibery_io
- group: commercial
  href: https://artifacts.apis.io/fibery/plans/fibery-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fibery-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fibery/rate-limits/fibery-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fibery-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fibery/finops/fibery-finops.yml
  title: ''
  type: FinOps
  url: finops/fibery-finops.yml
- group: other
  href: https://artifacts.apis.io/fibery/compliance/fibery-compliance.yml
  title: ''
  type: Attestations
  url: compliance/fibery-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/fibery-inc/skills
created: '2026-06-13'
description: Fibery is a connected work management platform with a REST API and GraphQL API for managing entities, databases, automation rules, collaborative documents, and custom workflow views. It supports webhooks, file uploads, rich text operations, and real-time change history for building integrations and automating workflows.
finops:
- has_sources: false
  method: generated
  name: Fibery Finops
  primary_unit: ''
  service_category: ''
  slug: fibery-finops
  template: true
graphqls:
- description: 'The Fibery GraphQL API provides a flexible interface for reading and mutating data in your Fibery workspace. The schema is dynamically generated from your workspace structure: every Database you creat'
  name: Fibery GraphQL API
  slug: fibery-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fibery.png
layout: provider
modified: '2026-06-13'
name: Fibery
nav: Providers
network: true
overview: 'Fibery is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including HTTP API, and 1 more. Tagged areas include Work Management, Project Management, Collaboration, No-Code, and Automation.


  Fibery''s developer surface includes documentation, engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Fibery Plans Pricing
  plan_count: 4
  slug: fibery-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: Fibery Rate Limits
  slug: fibery-rate-limits
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    base: 29.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.04
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 45.1
    developer_ergonomics: 17.9
    discoverability: 73.2
    operational_transparency: 16.7
  previous_composite: 28.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fibery/fibery-2026-06-20T181149.png
security:
- kind: domain-security
  name: Fibery Domain Security
  slug: fibery-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Fibery Trust Center
  slug: fibery-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
slug: fibery
tags:
- Work Management
- Project Management
- Collaboration
- No-Code
- Automation
- GraphQL
- Webhook
website: https://fibery.com
---
