---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    dry_run_mode: true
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
  score: 24.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Estuary Agentic Access
  operation_count: 22
  slug: estuary-agentic-access
  summary_line: 22 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.estuary.dev
  baseurl_source: declared
  description: The Auth API from Estuary — 5 operation(s) for auth.
  name: Estuary Auth API
  slug: estuary-auth-api
- baseURL: https://api.estuary.dev
  baseurl_source: declared
  description: The Captures API from Estuary — 2 operation(s) for captures.
  name: Estuary Captures API
  slug: estuary-captures-api
- baseURL: https://api.estuary.dev
  baseurl_source: declared
  description: The Collections API from Estuary — 3 operation(s) for collections.
  name: Estuary Collections API
  slug: estuary-collections-api
- baseURL: https://api.estuary.dev
  baseurl_source: declared
  description: The Connectors API from Estuary — 3 operation(s) for connectors.
  name: Estuary Connectors API
  slug: estuary-connectors-api
- baseURL: https://api.estuary.dev
  baseurl_source: declared
  description: The Drafts API from Estuary — 3 operation(s) for drafts.
  name: Estuary Drafts API
  slug: estuary-drafts-api
- baseURL: https://api.estuary.dev
  baseurl_source: declared
  description: The Materializations API from Estuary — 2 operation(s) for materializations.
  name: Estuary Materializations API
  slug: estuary-materializations-api
- baseURL: https://api.estuary.dev
  baseurl_source: declared
  description: The Publications API from Estuary — 1 operation(s) for publications.
  name: Estuary Publications API
  slug: estuary-publications-api
- baseURL: https://api.estuary.dev
  baseurl_source: declared
  description: The Tenants API from Estuary — 3 operation(s) for tenants.
  name: Estuary Tenants API
  slug: estuary-tenants-api
artifact_total: 24
collections:
- collection_type: open
  name: Estuary Flow Control Plane Auth API
  slug: open-estuary-auth-api
- collection_type: open
  name: Estuary Flow Control Plane Auth Captures API
  slug: open-estuary-captures-api
- collection_type: open
  name: Estuary Flow Control Plane Auth Collections API
  slug: open-estuary-collections-api
- collection_type: open
  name: Estuary Flow Control Plane Auth Connectors API
  slug: open-estuary-connectors-api
- collection_type: open
  name: Estuary Flow Control Plane Auth Drafts API
  slug: open-estuary-drafts-api
- collection_type: open
  name: Estuary Flow Control Plane Auth Materializations API
  slug: open-estuary-materializations-api
- collection_type: open
  name: Estuary Flow Control Plane Auth Publications API
  slug: open-estuary-publications-api
- collection_type: open
  name: Estuary Flow Control Plane Auth Tenants API
  slug: open-estuary-tenants-api
- collection_type: open
  name: Estuary Flow Control Plane API
  slug: open-estuary
common:
- group: other
  href: https://artifacts.apis.io/estuary/capabilities/estuary-capability-edges.yml
  title: Estuary Business Capability Map
  type: CapabilityMap
  url: capabilities/estuary-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/estuary/agentic-access/estuary-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/estuary-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/estuary/security/estuary-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/estuary-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/estuary/authentication/estuary-authentication.yml
  title: ''
  type: Authentication
  url: authentication/estuary-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/estuary
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/estuary-tech
- group: company
  title: ''
  type: Website
  url: https://estuary.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.estuary.dev
- group: commercial
  href: https://artifacts.apis.io/estuary/plans/estuary-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/estuary-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/estuary/rate-limits/estuary-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/estuary-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/estuary/finops/estuary-finops.yml
  title: ''
  type: FinOps
  url: finops/estuary-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://estuary.dev/blog/rss.xml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/estuary/agent-skills
created: '2026-07-01'
description: Estuary builds Estuary Flow, a real-time data movement platform for streaming ETL and change data capture (CDC). Flow captures data from databases, warehouses, and SaaS systems into durable collections and materializes those collections back out to destinations. The Flow control plane exposes a Supabase/PostgREST-based REST API (Bearer refresh/access tokens) covering captures, materializations, collections, catalog drafts and publications, connectors, and tenants/billing, while the data plane is driven declaratively via the flowctl CLI and a Gitops model.
finops:
- has_sources: true
  method: generated
  name: Estuary Finops
  primary_unit: ''
  service_category: Analytics
  slug: estuary-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/estuary.png
layout: provider
modified: '2026-07-01'
name: Estuary
nav: Providers
network: true
overview: 'Estuary publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Auth API, Captures API, Collections API, and 5 more. Tagged areas include Data Integration, Streaming ETL, Change Data Capture, Real-Time Data, and Data Pipeline.


  The Estuary catalog on APIs.io includes 1 Spectral governance ruleset.


  Estuary''s developer surface includes authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Estuary Plans Pricing
  plan_count: 3
  slug: estuary-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 5
  name: Estuary Rate Limits
  slug: estuary-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Estuary API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: estuary-rules
score:
  band: thin
  composite: 30.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 31.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.92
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
    contract_quality: 48.5
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 30.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/estuary/estuary-2026-07-25T213644.png
security:
- kind: authentication
  name: Estuary Authentication
  slug: estuary-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Estuary Domain Security
  slug: estuary-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: estuary
tags:
- Data Integration
- Streaming ETL
- Change Data Capture
- Real-Time Data
- Data Pipeline
website: https://estuary.dev/
---
