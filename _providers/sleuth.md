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
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
    openapi_examples: verified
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
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Sleuth Agentic Access
  operation_count: 4
  slug: sleuth-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 1
apis:
- description: Sleuth's primary public API, built on GraphQL - the same API Sleuth uses internally - for managing projects, environments, deployments, and metrics, with an interactive GraphiQL explorer at the endpoi
  name: Sleuth GraphQL API
  slug: graphql
- description: Outbound webhook automation action that sends an HTTP POST with a JSON deployment payload to a URL of your choosing, signed with X-SLEUTH-TIMESTAMP and X-SLEUTH-SIGNATURE headers (Slack-style verifica
  name: Sleuth Webhook Actions
  slug: webhooks
- baseURL: https://app.sleuth.io/api/1
  baseurl_source: declared
  description: The Deployments API from Sleuth — 1 operation(s) for deployments.
  name: Sleuth Deployments API
  slug: sleuth-deployments-api
- baseURL: https://app.sleuth.io/api/1
  baseurl_source: declared
  description: The Impact API from Sleuth — 2 operation(s) for impact.
  name: Sleuth Impact API
  slug: sleuth-impact-api
- baseURL: https://app.sleuth.io/api/1
  baseurl_source: declared
  description: The Manual Changes API from Sleuth — 1 operation(s) for manual changes.
  name: Sleuth Manual Changes API
  slug: sleuth-manual-changes-api
artifact_total: 17
collections:
- collection_type: open
  name: Sleuth Deployment & Impact Registration Deployments API
  slug: open-sleuth-deployments-api
- collection_type: open
  name: Sleuth Deployment & Registration Deployments Impact API
  slug: open-sleuth-impact-api
- collection_type: open
  name: Sleuth Deployment & Impact Registration Deployments Manual Changes API
  slug: open-sleuth-manual-changes-api
- collection_type: open
  name: Sleuth Deployment & Impact Registration API
  slug: open-sleuth
common:
- group: agent
  href: https://artifacts.apis.io/sleuth/agentic-access/sleuth-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sleuth-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sleuth/security/sleuth-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sleuth-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sleuth/security/sleuth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleuth-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sleuth/authentication/sleuth-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sleuth-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sleuth-io
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sleuth-io
- group: company
  title: ''
  type: Website
  url: https://www.sleuth.io
- group: docs
  title: ''
  type: Documentation
  url: https://help.sleuth.io/sleuth-dora/sleuth-api
- group: commercial
  href: https://artifacts.apis.io/sleuth/plans/sleuth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sleuth-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sleuth/rate-limits/sleuth-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sleuth-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sleuth/finops/sleuth-finops.yml
  title: ''
  type: FinOps
  url: finops/sleuth-finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sleuth-io/skills-repository
created: '2026-06-21'
description: Sleuth is a deployment-based DORA metrics platform that tracks software delivery performance. Teams register deployments, manual changes, and custom impact values through Sleuth's REST registration API and GraphQL surface, then Sleuth computes the four DORA metrics (deploy frequency, lead time, change failure rate, and mean time to recovery) across projects and environments.
finops:
- has_sources: true
  method: generated
  name: Sleuth Finops
  primary_unit: ''
  service_category: Developer Tools and Observability
  slug: sleuth-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sleuth.png
layout: provider
modified: '2026-06-21'
name: Sleuth
nav: Providers
network: true
overview: 'Sleuth publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Deployments API, Impact API, Manual Changes API, and 2 more. Tagged areas include DORA, DevOps, Deployment Tracking, Engineering Metrics, and Continuous Delivery.


  The Sleuth catalog on APIs.io includes 1 Spectral governance ruleset.


  Sleuth''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Sleuth Plans Pricing
  plan_count: 3
  slug: sleuth-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Sleuth Rate Limits
  slug: sleuth-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Sleuth API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: sleuth-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.62
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 57.3
    developer_ergonomics: 35.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 32.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sleuth/sleuth-2026-09-02T155838.png
security:
- kind: authentication
  name: Sleuth Authentication
  slug: sleuth-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Sleuth Domain Security
  slug: sleuth-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Sleuth Trust Center
  slug: sleuth-trust-center
  summary_line: SOC 2
slug: sleuth
tags:
- DORA
- DevOps
- Deployment Tracking
- Engineering Metrics
- Continuous Delivery
website: https://www.sleuth.io
---
