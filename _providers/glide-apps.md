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
    agent_skills: verified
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
    markdown_negotiation: true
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Glide Agentic Access
  operation_count: 27
  slug: glide-apps-agentic-access
  summary_line: 27 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.glideapps.com
  baseurl_source: declared
  description: Stage large data payloads in serial chunks for bulk loads.
  name: Glide Stashes API
  slug: glide-apps-stashes-api
- baseURL: https://api.glideapps.com
  baseurl_source: declared
  description: Create, overwrite, and list Big Tables.
  name: Glide Tables API
  slug: glide-apps-tables-api
- baseURL: https://api.glideapps.com
  baseurl_source: declared
  description: The Apps API from Glide — 8 operation(s) for apps.
  name: Glide Apps API
  slug: glide-apps-apps-api
- baseURL: https://api.glideapps.com
  baseurl_source: declared
  description: The Jobs API from Glide — 1 operation(s) for jobs.
  name: Glide Jobs API
  slug: glide-apps-jobs-api
- baseURL: https://api.glideapps.com
  baseurl_source: declared
  description: The Me API from Glide — 1 operation(s) for me.
  name: Glide Me API
  slug: glide-apps-me-api
artifact_total: 18
collections:
- collection_type: open
  name: Glide Queries API
  slug: open-glide-apps-queries-api
- collection_type: open
  name: Glide Queries Rows API
  slug: open-glide-apps-rows-api
- collection_type: open
  name: Glide Queries Stashes API
  slug: open-glide-apps-stashes-api
- collection_type: open
  name: Glide Queries Tables API
  slug: open-glide-apps-tables-api
- collection_type: open
  name: Glide API
  slug: open-glide-apps
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.glideapps.com/pricing
- group: agent
  href: https://artifacts.apis.io/glide-apps/agentic-access/glide-apps-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glide-apps-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/glide-apps/security/glide-apps-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/glide-apps-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/glide-apps/security/glide-apps-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glide-apps-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/glide-apps/authentication/glide-apps-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glide-apps-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/glideapps
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/glideapps
- group: company
  title: ''
  type: Website
  url: https://www.glideapps.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.glideapps.com/docs
- group: commercial
  href: https://artifacts.apis.io/glide-apps/plans/glide-apps-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glide-apps-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/glide-apps/rate-limits/glide-apps-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/glide-apps-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/glide-apps/finops/glide-apps-finops.yml
  title: ''
  type: FinOps
  url: finops/glide-apps-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.glideapps.com/blog
- group: other
  href: https://artifacts.apis.io/glide-apps/compliance/glide-apps-compliance.yml
  title: ''
  type: Attestations
  url: compliance/glide-apps-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glideapps/glide-code
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glideapps/fake-openai
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/glideapps/mcp
created: '2026-06-20'
description: Glide is a no-code platform for building custom business apps from your data. The Glide REST API (v2) lets you programmatically work with Glide Big Tables - creating tables, listing and paginating rows, adding, updating, and deleting rows, staging large batches with stashes, and querying tables with SQL - using a Bearer API token.
finops:
- has_sources: true
  method: generated
  name: Glide Finops
  primary_unit: ''
  service_category: Application Development and No-Code
  slug: glide-apps-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/glide-apps.png
layout: provider
modified: '2026-06-20'
name: Glide
nav: Providers
network: true
overview: 'Glide publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Stashes API, Tables API, Apps API, and 2 more. Tagged areas include No-Code, App Builder, Tables, Big Tables, and Data.


  The Glide catalog on APIs.io includes 1 Spectral governance ruleset.


  Glide''s developer surface includes pricing, authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Glide Plans Pricing
  plan_count: 5
  slug: glide-apps-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: Glide Rate Limits
  slug: glide-apps-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Glide API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 3
  slug: glide-apps-rules
score:
  band: developing
  composite: 40.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.1
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 13.6
    contract_quality: 57.4
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 40.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/glide-apps/glide-apps-2026-06-20T181910.png
security:
- kind: authentication
  name: Glide Authentication
  slug: glide-apps-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Glide Domain Security
  slug: glide-apps-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Glide Trust Center
  slug: glide-apps-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: glide-apps
tags:
- No-Code
- App Builder
- Tables
- Big Tables
- Data
- Artificial Intelligence
website: https://www.glideapps.com
---
