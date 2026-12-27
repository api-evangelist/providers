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
  band: agent-ready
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
    error_semantics: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: OpenFeature Agentic Access
  operation_count: 2
  slug: openfeature-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: /
  baseurl_source: spec
  description: '**Required**: Core APIs to implement to support OFREP. *This is the minimum set of APIs required for a flag management system to be OFREP compatible.*'
  name: OpenFeature OFREP Core API
  slug: openfeature-ofrep-core-api
artifact_total: 9
collections:
- collection_type: open
  name: OpenFeature Remote Evaluation Protocol (OFREP) OFREP Core API
  slug: open-openfeature-ofrep-core-api
common:
- group: commercial
  href: https://artifacts.apis.io/openfeature/plans/openfeature-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openfeature-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openfeature/rate-limits/openfeature-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openfeature-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openfeature/finops/openfeature-finops.yml
  title: ''
  type: FinOps
  url: finops/openfeature-finops.yml
- group: other
  href: https://artifacts.apis.io/openfeature/capabilities/openfeature-capability-edges.yml
  title: OpenFeature Business Capability Map
  type: CapabilityMap
  url: capabilities/openfeature-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.openfeature.dev/
- group: agent
  href: https://artifacts.apis.io/openfeature/agentic-access/openfeature-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openfeature-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openfeature/security/openfeature-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openfeature-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openfeature/authentication/openfeature-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openfeature-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openfeature
- group: docs
  title: OpenFeature Documentation
  type: Documentation
  url: https://openfeature.dev/docs/
- group: build
  title: OpenFeature GitHub
  type: GitHubOrg
  url: https://github.com/open-feature
- group: build
  title: ''
  type: Integrations
  url: https://openfeature.dev/ecosystem/
- group: company
  title: ''
  type: Blog
  url: https://openfeature.dev/blog/rss.xml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/open-feature/protocol/blob/98c4e0de5583c0d79dd938b82975c80125335e92/.spectral.yaml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/open-feature/skills
created: '2026-03-16'
description: OpenFeature is a CNCF incubating open specification for feature flag management. It provides a vendor-agnostic API for evaluating feature flags, enabling developers to use a consistent interface regardless of the underlying feature flag provider. OpenFeature offers SDKs in multiple languages including Go, Java, JavaScript, Python, PHP, and .NET with a provider-based architecture.
finops:
- has_sources: false
  method: generated
  name: OpenFeature Finops
  primary_unit: request
  service_category: API
  slug: openfeature-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openfeature.png
layout: provider
modified: '2026-05-19'
name: OpenFeature
nav: Providers
network: true
overview: 'OpenFeature publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: OFREP Core API. Tagged areas include Cloud-Native, Feature Flags, Feature Management, Incubating, and SDK.


  The OpenFeature catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenFeature''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: OpenFeature Plans Pricing
  plan_count: 3
  slug: openfeature-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: OpenFeature Rate Limits
  slug: openfeature-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: OpenFeature — protocol rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: openfeature-protocol-spectral-rules
score:
  band: thin
  composite: 30.0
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
    base: 31.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 43.0
    catalog_earned_first_party: 5.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 15.2
    contract_quality: 59.3
    developer_ergonomics: 29.5
    discoverability: 64.3
    operational_transparency: 11.9
  previous_composite: 30.0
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
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/openfeature/openfeature-2026-06-20T191000.png
security:
- kind: authentication
  name: OpenFeature Authentication
  slug: openfeature-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OpenFeature Domain Security
  slug: openfeature-domain-security
  summary_line: TLSv1.3 · HSTS
slug: openfeature
tags:
- Cloud-Native
- Feature Flags
- Feature Management
- Incubating
- SDK
- Specification
website: https://www.openfeature.dev/
---
