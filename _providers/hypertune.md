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
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Hypertune Agentic Access
  operation_count: 2
  slug: hypertune-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Programmatic and Git-based management of flags, experiments, and configuration. Hypertune versions all flags, experiments, analytics events, and app configuration together in a single Git-based histor
  name: Hypertune Management API
  slug: hypertune-management-api
- baseURL: https://edge.hypertune.com
  baseurl_source: declared
  description: The Graph QL API from Hypertune — 1 operation(s) for graph ql.
  name: Hypertune Graph QL API
  slug: hypertune-graph-ql-api
artifact_total: 12
collections:
- collection_type: open
  name: Hypertune Edge GraphQL API
  slug: open-hypertune-graphql-api
- collection_type: open
  name: Hypertune Edge API
  slug: open-hypertune
common:
- group: other
  href: https://artifacts.apis.io/hypertune/capabilities/hypertune-capability-edges.yml
  title: Hypertune Business Capability Map
  type: CapabilityMap
  url: capabilities/hypertune-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hypertune/agentic-access/hypertune-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hypertune-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/hypertune/security/hypertune-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hypertune-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/hypertune/authentication/hypertune-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hypertune-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hypertunehq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hypertune
- group: company
  title: ''
  type: Website
  url: https://www.hypertune.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.hypertune.com
- group: commercial
  href: https://artifacts.apis.io/hypertune/plans/hypertune-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hypertune-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/hypertune/rate-limits/hypertune-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hypertune-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/hypertune/finops/hypertune-finops.yml
  title: ''
  type: FinOps
  url: finops/hypertune-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hypertune.com/blog
created: '2026-06-20'
description: Hypertune is a type-safe, Git-based platform for feature flags, A/B testing, experimentation, analytics, and app configuration. Flag logic is authored in Hyperlang and modeled as a GraphQL schema; SDKs use a CLI to generate fully typed clients, fetch flag logic once from Hypertune Edge (Cloudflare CDN) at initialization, then evaluate flags locally and synchronously in memory. A GraphQL Edge API offers a no-SDK path, and analytics events are flushed back to Hypertune Edge in the background.
finops:
- has_sources: true
  method: generated
  name: Hypertune Finops
  primary_unit: ''
  service_category: Developer Tools
  slug: hypertune-finops
  template: false
graphqls:
- description: Conceptual, representative GraphQL schema for the [Hypertune](https://www.hypertune.com/)
  name: Hypertune GraphQL Schema
  slug: hypertune-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hypertune.png
layout: provider
modified: '2026-06-20'
name: Hypertune
nav: Providers
network: true
overview: 'Hypertune publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Graph QL API, and 1 more. Tagged areas include Feature Flags, Experimentation, A/B Testing, Analytics, and App Configuration.


  The Hypertune catalog on APIs.io includes 1 Spectral governance ruleset.


  Hypertune''s developer surface includes authentication, documentation, engineering blog, and 9 more developer resources.'
plans:
- name: Hypertune Plans Pricing
  plan_count: 4
  slug: hypertune-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 5
  name: Hypertune Rate Limits
  slug: hypertune-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Hypertune API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: hypertune-rules
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 49.7
    developer_ergonomics: 15.1
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 24.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hypertune/hypertune-2026-06-20T183051.png
security:
- kind: authentication
  name: Hypertune Authentication
  slug: hypertune-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Hypertune Domain Security
  slug: hypertune-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hypertune
tags:
- Feature Flags
- Experimentation
- A/B Testing
- Analytics
- App Configuration
- GraphQL
- Edge
website: https://www.hypertune.com
---
