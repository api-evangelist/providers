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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.5
  scored_at: '2026-12-26'
api_count: 6
apis:
- description: Create, list, clone, export, and delete projects, and manage the environments (production, staging, etc.) within each project, via GraphQL queries and mutations.
  name: Zeabur Projects API
  slug: zeabur-projects-api
- description: Create services from git repositories, uploaded zips, Dockerfiles, or prebuilt marketplace codes; restart, suspend, redeploy, update image tags, read metrics/ports, and run commands inside running ser
  name: Zeabur Services API
  slug: zeabur-services-api
- description: List and inspect deployments for a service and environment, fetch the latest deployment, read build and runtime logs, and stream logs in real time via graphql-ws subscriptions.
  name: Zeabur Deployments API
  slug: zeabur-deployments-api
- description: List and update environment variables scoped to a service within an environment, for injecting configuration and secrets into deployed workloads.
  name: Zeabur Environment Variables API
  slug: zeabur-environment-variables-api
- description: Bind generated (*.zeabur.app) or custom domains to a service, list bound domains, check domain availability, and remove domain bindings.
  name: Zeabur Domains API
  slug: zeabur-domains-api
- description: List and retrieve deploy templates, deploy a template spec into a project, create and update custom templates from spec YAML, and enumerate available deploy regions (including generic bring-your-own-s
  name: Zeabur Templates & Regions API
  slug: zeabur-templates-api
artifact_total: 13
collections:
- collection_type: open
  name: Zeabur GraphQL API
  slug: open-zeabur
common:
- group: auth
  href: https://artifacts.apis.io/zeabur/security/zeabur-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zeabur-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zeabur/security/zeabur-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeabur-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zeabur
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zeabur
- group: company
  title: ''
  type: Website
  url: https://zeabur.com/
- group: docs
  title: ''
  type: Documentation
  url: https://zeabur.com/docs
- group: commercial
  href: https://artifacts.apis.io/zeabur/plans/zeabur-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zeabur-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zeabur/rate-limits/zeabur-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zeabur-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zeabur/finops/zeabur-finops.yml
  title: ''
  type: FinOps
  url: finops/zeabur-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://zeabur.com/blogs
- group: other
  href: https://artifacts.apis.io/zeabur/compliance/zeabur-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zeabur-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zeabur/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/zeabur/toolkit-skills
created: '2026-07-01'
description: Zeabur is a deploy-anything cloud platform (PaaS) that ships applications, databases, and services with one click. Its public API is GraphQL-first, exposing projects, environments, services, deployments, environment variables, domains, regions, and templates through a single endpoint at https://api.zeabur.com/graphql.
finops:
- has_sources: true
  method: generated
  name: Zeabur Finops
  primary_unit: ''
  service_category: Compute
  slug: zeabur-finops
  template: false
graphqls:
- description: 'Zeabur is a deploy-anything cloud platform (PaaS) that deploys applications, databases, and services with one click. Its public API is **GraphQL-first**: a single endpoint exposes the entire platform '
  name: Zeabur GraphQL API
  slug: zeabur-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zeabur.png
layout: provider
modified: '2026-07-01'
name: Zeabur
nav: Providers
network: true
overview: 'Zeabur is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Platform-as-a-Service, Deployment, Cloud, DevOps, and GraphQL.


  Zeabur''s developer surface includes documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Zeabur Plans Pricing
  plan_count: 3
  slug: zeabur-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Zeabur Rate Limits
  slug: zeabur-rate-limits
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 25.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.49
  coverage:
    artifact_dirs: 12
    catalog_earned: 46.0
    catalog_earned_first_party: 0.0
    catalog_gap: 69.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 17.9
    discoverability: 71.4
    operational_transparency: 11.9
  previous_composite: 24.5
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
screenshot: https://apis.io/screenshots/zeabur/zeabur-2026-10-11T195108.png
security:
- kind: domain-security
  name: Zeabur Domain Security
  slug: zeabur-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Zeabur Trust Center
  slug: zeabur-trust-center
  summary_line: SOC 2
slug: zeabur
tags:
- Platform-as-a-Service
- Deployment
- Cloud
- DevOps
- GraphQL
website: https://zeabur.com/
---
