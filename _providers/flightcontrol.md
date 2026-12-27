---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - '{''url'': ''https://www.flightcontrol.dev'', ''status'': 301, ''note'': ''declared website redirects to https://www.ravion.com/?from=flightcontrol — a different registrable domain (flightcontrol.dev -> ravion.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 21.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Flightcontrol Agentic Access
  operation_count: 10
  slug: flightcontrol-agentic-access
  summary_line: 10 operations · 5 acting
api_count: 1
apis:
- description: 'Version-controlled flightcontrol.json (or flightcontrol.cue) declaring environments, services, regions, sources, and environment variables that drive AWS provisioning; a published JSON Schema enables '
  name: Flightcontrol Config-as-Code
  slug: flightcontrol-config-as-code
- baseURL: https://api.flightcontrol.dev/v1
  baseurl_source: declared
  description: The CloudFront API from Flightcontrol — 2 operation(s) for cloudfront.
  name: Flightcontrol CloudFront API
  slug: flightcontrol-cloudfront-api
- baseURL: https://api.flightcontrol.dev/v1
  baseurl_source: declared
  description: The Deploy Hooks API from Flightcontrol — 2 operation(s) for deploy hooks.
  name: Flightcontrol Deploy Hooks API
  slug: flightcontrol-deploy-hooks-api
- baseURL: https://api.flightcontrol.dev/v1
  baseurl_source: declared
  description: The Deployments API from Flightcontrol — 1 operation(s) for deployments.
  name: Flightcontrol Deployments API
  slug: flightcontrol-deployments-api
- baseURL: https://api.flightcontrol.dev/v1
  baseurl_source: declared
  description: The Environment Variables API from Flightcontrol — 1 operation(s) for environment variables.
  name: Flightcontrol Environment Variables API
  slug: flightcontrol-environment-variables-api
- baseURL: https://api.flightcontrol.dev/v1
  baseurl_source: declared
  description: The Environments API from Flightcontrol — 1 operation(s) for environments.
  name: Flightcontrol Environments API
  slug: flightcontrol-environments-api
- baseURL: https://api.flightcontrol.dev/v1
  baseurl_source: declared
  description: The Services API from Flightcontrol — 2 operation(s) for services.
  name: Flightcontrol Services API
  slug: flightcontrol-services-api
artifact_total: 21
collections:
- collection_type: open
  name: Flightcontrol Management CloudFront API
  slug: open-flightcontrol-cloudfront-api
- collection_type: open
  name: Flightcontrol Management CloudFront Deploy Hooks API
  slug: open-flightcontrol-deploy-hooks-api
- collection_type: open
  name: Flightcontrol Management CloudFront Deployments API
  slug: open-flightcontrol-deployments-api
- collection_type: open
  name: Flightcontrol Management CloudFront Environment Variables API
  slug: open-flightcontrol-environment-variables-api
- collection_type: open
  name: Flightcontrol Management CloudFront Environments API
  slug: open-flightcontrol-environments-api
- collection_type: open
  name: Flightcontrol Management CloudFront Services API
  slug: open-flightcontrol-services-api
- collection_type: open
  name: Flightcontrol Management API
  slug: open-flightcontrol
common:
- group: other
  href: https://artifacts.apis.io/flightcontrol/capabilities/flightcontrol-capability-edges.yml
  title: Flightcontrol Business Capability Map
  type: CapabilityMap
  url: capabilities/flightcontrol-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flightcontrol/agentic-access/flightcontrol-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flightcontrol-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/flightcontrol/security/flightcontrol-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightcontrol-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/flightcontrol/authentication/flightcontrol-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flightcontrol-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/flightcontrol
- group: company
  title: ''
  type: Website
  url: https://www.flightcontrol.dev
- group: docs
  title: ''
  type: Documentation
  url: https://www.flightcontrol.dev/docs
- group: commercial
  href: https://artifacts.apis.io/flightcontrol/plans/flightcontrol-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/flightcontrol-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/flightcontrol/rate-limits/flightcontrol-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/flightcontrol-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/flightcontrol/finops/flightcontrol-finops.yml
  title: ''
  type: FinOps
  url: finops/flightcontrol-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.flightcontrol.dev/blog
created: '2026-06-20'
description: Flightcontrol deploys applications to your own AWS account with a Heroku-like developer experience. It provisions and manages AWS infrastructure from a flightcontrol.json config-as-code file and exposes an HTTP management API for triggering deployments, managing environments, services, environment variables, scaling, jobs, domains, and CloudFront cache invalidation.
finops:
- has_sources: true
  method: generated
  name: Flightcontrol Finops
  primary_unit: ''
  service_category: Developer Tools and Deployment
  slug: flightcontrol-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/flightcontrol.png
layout: provider
modified: '2026-06-20'
name: Flightcontrol
nav: Providers
network: true
overview: 'Flightcontrol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including CloudFront API, Deploy Hooks API, Deployments API, and 4 more. Tagged areas include Deployment, Amazon Web Services, Platform-as-a-Service, Infrastructure, and DevOps.


  The Flightcontrol catalog on APIs.io includes 1 Spectral governance ruleset.


  Flightcontrol''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Flightcontrol Plans Pricing
  plan_count: 4
  slug: flightcontrol-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 3
  name: Flightcontrol Rate Limits
  slug: flightcontrol-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Flightcontrol API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: flightcontrol-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 52.9
    catalog_earned_first_party: 0.0
    catalog_gap: 62.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 59.3
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/flightcontrol/flightcontrol-2026-06-20T181311.png
security:
- kind: authentication
  name: Flightcontrol Authentication
  slug: flightcontrol-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Flightcontrol Domain Security
  slug: flightcontrol-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: flightcontrol
tags:
- Deployment
- Amazon Web Services
- Platform-as-a-Service
- Infrastructure
- DevOps
website: https://www.flightcontrol.dev
---
