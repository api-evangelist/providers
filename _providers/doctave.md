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
    openapi_examples: false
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Doctave Agentic Access
  operation_count: 14
  slug: doctave-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.doctave.com/v1
  baseurl_source: spec
  description: Trigger and monitor documentation site deployments.
  name: Doctave Deployments API
  slug: doctave-deployments-api
- baseURL: https://api.doctave.com/v1
  baseurl_source: spec
  description: Create, read, update, and delete documentation pages.
  name: Doctave Pages API
  slug: doctave-pages-api
- baseURL: https://api.doctave.com/v1
  baseurl_source: spec
  description: Search across documentation site content.
  name: Doctave Search API
  slug: doctave-search-api
- baseURL: https://api.doctave.com/v1
  baseurl_source: spec
  description: Manage documentation sites and their configurations.
  name: Doctave Sites API
  slug: doctave-sites-api
artifact_total: 19
collections:
- collection_type: open
  name: Doctave Deployments API
  slug: open-doctave-deployments-api
- collection_type: open
  name: Doctave API
  slug: open-doctave-doctave
- collection_type: open
  name: Doctave Deployments Pages API
  slug: open-doctave-pages-api
- collection_type: open
  name: Doctave Deployments Search API
  slug: open-doctave-search-api
- collection_type: open
  name: Doctave Deployments Sites API
  slug: open-doctave-sites-api
common:
- group: commercial
  href: https://artifacts.apis.io/doctave/plans/doctave-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/doctave-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/doctave/rate-limits/doctave-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/doctave-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/doctave/finops/doctave-finops.yml
  title: ''
  type: FinOps
  url: finops/doctave-finops.yml
- group: other
  href: https://artifacts.apis.io/doctave/capabilities/doctave-capability-edges.yml
  title: Doctave Business Capability Map
  type: CapabilityMap
  url: capabilities/doctave-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/doctave/agentic-access/doctave-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/doctave-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/doctave/security/doctave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/doctave-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/doctave/authentication/doctave-authentication.yml
  title: ''
  type: Authentication
  url: authentication/doctave-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Doctave
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/doctave
- group: company
  title: Doctave
  type: Website
  url: https://www.doctave.com/
- group: docs
  title: Documentation
  type: Documentation
  url: https://docs.doctave.com/
- group: company
  title: Blog
  type: Blog
  url: https://www.doctave.com/blog
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.doctave.com/pricing
created: '2025-01-08'
description: Doctave is a platform for building modern technical documentation sites. Bring your guides, your API references and SDK documentation, and build developer portals that make your product stand out. It supports a docs-as-code workflow powered by Markdown and OpenAPI, with Git-friendly version control, full-text search, and automated deployments.
finops:
- has_sources: false
  method: generated
  name: Doctave Finops
  primary_unit: request
  service_category: API
  slug: doctave-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/doctave.png
json_schemas:
- name: Doctave Deployment
  property_count: 13
  slug: doctave-deployment
- name: Doctave Site
  property_count: 12
  slug: doctave-site
jsonld:
- class_count: 33
  name: Doctave Context
  property_count: 3
  slug: doctave-context
layout: provider
modified: '2026-05-19'
name: Doctave
nav: Providers
network: true
overview: 'Doctave publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Deployments API, Pages API, Search API, and 1 more. Tagged areas include Documentation, OpenAPI, Platform, and Portal.


  The Doctave catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Doctave''s developer surface includes authentication, documentation, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: Doctave Plans Pricing
  plan_count: 3
  slug: doctave-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Doctave Rate Limits
  slug: doctave-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Doctave — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: doctave-jsonschema-spectral-rules
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.82
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.3
    catalog_earned_first_party: 0.0
    catalog_gap: 70.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 9.8
    contract_quality: 64.3
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 11.9
  previous_composite: 29.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/doctave/doctave-2026-06-20T180112.png
security:
- kind: authentication
  name: Doctave Authentication
  slug: doctave-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Doctave Domain Security
  slug: doctave-domain-security
  summary_line: TLSv1.3 · DMARC
slug: doctave
tags:
- Documentation
- OpenAPI
- Platform
- Portal
website: https://www.doctave.com/
---
