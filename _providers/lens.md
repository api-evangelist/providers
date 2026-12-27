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
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Lens Agentic Access
  operation_count: 15
  slug: lens-agentic-access
  summary_line: 15 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.lens.org
  baseurl_source: declared
  description: Search and retrieve global patent records.
  name: Lens Patents API
  slug: lens-patents-api
- baseURL: https://api.lens.org
  baseurl_source: declared
  description: Search and retrieve scholarly works.
  name: Lens Scholarly API
  slug: lens-scholarly-api
- baseURL: https://api.lens.org
  baseurl_source: declared
  description: Bulk files Operations
  name: Lens Bulk API
  slug: lens-bulk-api
- baseURL: https://api.lens.org
  baseurl_source: declared
  description: Collection Operations
  name: Lens Collections API
  slug: lens-collections-api
artifact_total: 14
collections:
- collection_type: open
  name: Lens Patents API
  slug: open-lens-patents-api
- collection_type: open
  name: Lens Patents Scholarly API
  slug: open-lens-scholarly-api
- collection_type: open
  name: Lens API
  slug: open-lens
common:
- group: other
  href: https://artifacts.apis.io/lens/capabilities/lens-capability-edges.yml
  title: Lens Business Capability Map
  type: CapabilityMap
  url: capabilities/lens-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/lens/rate-limits/lens-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lens-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lens/finops/lens-finops.yml
  title: ''
  type: FinOps
  url: finops/lens-finops.yml
- group: agent
  href: https://artifacts.apis.io/lens/agentic-access/lens-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lens-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lens/security/lens-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lens-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lens/authentication/lens-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lens-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lensapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/k8slens
- group: company
  title: ''
  type: Website
  url: https://www.lens.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.api.lens.org/
- group: commercial
  title: ''
  type: Plans
  url: https://www.lens.org/lens/user/subscriptions
- group: company
  title: ''
  type: About
  url: https://www.lens.org/lens/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lens.org/lens/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lens.org/lens/privacy-policy
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lensapp/mirantis-agent-platform-admin-skill
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/lensapp/prism-k8s-rightsizing-skills
created: '2025-02-06'
description: Lens is an open knowledge platform from Cambia that aggregates global scholarly works and patent records and exposes them through a REST API. The versioned API supports rich Elasticsearch-style queries, cursor pagination, and field projection across the full Lens scholarly and patent corpora, enabling research, science policy, technology landscape, and patent intelligence applications.
finops:
- has_sources: false
  method: generated
  name: Lens Finops
  primary_unit: request
  service_category: API
  slug: lens-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lens.png
layout: provider
modified: '2026-05-19'
name: Lens
nav: Providers
network: true
overview: 'Lens publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Patents API, Scholarly API, Bulk API, and 1 more. Tagged areas include Scholarly, Patents, Research, Science, and Open Data.


  The Lens catalog on APIs.io includes 1 Spectral governance ruleset.


  Lens'' developer surface includes authentication, documentation, and 14 more developer resources.'
plans:
- name: Lens Plans Pricing
  plan_count: 3
  slug: lens-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Lens Rate Limits
  slug: lens-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Lens API Rules
  rule_count: 55
  severity_counts:
    error: 47
    hint: 0
    info: 6
    warn: 2
  slug: lens-rules
score:
  band: thin
  composite: 30.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 18.4
      score: 16.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.74
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 47.4
    developer_ergonomics: 27.2
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lens/lens-2026-06-20T184429.png
security:
- kind: authentication
  name: Lens Authentication
  slug: lens-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Lens Domain Security
  slug: lens-domain-security
  summary_line: TLSv1.2 · DMARC
slug: lens
tags:
- Scholarly
- Patents
- Research
- Science
- Open Data
website: https://www.lens.org/
---
