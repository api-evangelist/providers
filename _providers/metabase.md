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
  score: 23.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Metabase Agentic Access
  operation_count: 24
  slug: metabase-agentic-access
  summary_line: 24 operations · 11 acting
api_count: 1
apis:
- baseURL: https://your-metabase-instance.com/api
  baseurl_source: spec
  description: Saved questions used to power dashboards and embedded analytics.
  name: Metabase Cards API
  slug: metabase-cards-api
- baseURL: https://your-metabase-instance.com/api
  baseurl_source: spec
  description: Organize dashboards, questions, and pulses.
  name: Metabase Collections API
  slug: metabase-collections-api
- baseURL: https://your-metabase-instance.com/api
  baseurl_source: spec
  description: Build and manage interactive dashboards.
  name: Metabase Dashboards API
  slug: metabase-dashboards-api
- baseURL: https://your-metabase-instance.com/api
  baseurl_source: spec
  description: Manage data source connections and metadata.
  name: Metabase Databases API
  slug: metabase-databases-api
- baseURL: https://your-metabase-instance.com/api
  baseurl_source: spec
  description: Execute ad-hoc queries against connected databases.
  name: Metabase Datasets API
  slug: metabase-datasets-api
- baseURL: https://your-metabase-instance.com/api
  baseurl_source: spec
  description: Group and permission management.
  name: Metabase Permissions API
  slug: metabase-permissions-api
- baseURL: https://your-metabase-instance.com/api
  baseurl_source: spec
  description: Search across cards, dashboards, collections, and more.
  name: Metabase Search API
  slug: metabase-search-api
- baseURL: https://your-metabase-instance.com/api
  baseurl_source: spec
  description: Authentication and session management.
  name: Metabase Sessions API
  slug: metabase-sessions-api
- baseURL: https://your-metabase-instance.com/api
  baseurl_source: spec
  description: Global application settings.
  name: Metabase Settings API
  slug: metabase-settings-api
- baseURL: https://your-metabase-instance.com/api
  baseurl_source: spec
  description: User account management.
  name: Metabase Users API
  slug: metabase-users-api
artifact_total: 29
collections:
- collection_type: open
  name: Metabase Cards API
  slug: open-metabase-cards-api
- collection_type: open
  name: Metabase Cards Collections API
  slug: open-metabase-collections-api
- collection_type: open
  name: Metabase Cards Dashboards API
  slug: open-metabase-dashboards-api
- collection_type: open
  name: Metabase Cards Databases API
  slug: open-metabase-databases-api
- collection_type: open
  name: Metabase Cards Datasets API
  slug: open-metabase-datasets-api
- collection_type: open
  name: Metabase Cards Permissions API
  slug: open-metabase-permissions-api
- collection_type: open
  name: Metabase Cards Search API
  slug: open-metabase-search-api
- collection_type: open
  name: Metabase Cards Sessions API
  slug: open-metabase-sessions-api
- collection_type: open
  name: Metabase Cards Settings API
  slug: open-metabase-settings-api
- collection_type: open
  name: Metabase Cards Users API
  slug: open-metabase-users-api
- collection_type: open
  name: Metabase API
  slug: open-metabase
common:
- group: commercial
  href: https://artifacts.apis.io/metabase/plans/metabase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metabase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/metabase/rate-limits/metabase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metabase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/metabase/finops/metabase-finops.yml
  title: ''
  type: FinOps
  url: finops/metabase-finops.yml
- group: other
  href: https://artifacts.apis.io/metabase/capabilities/metabase-capability-edges.yml
  title: Metabase Business Capability Map
  type: CapabilityMap
  url: capabilities/metabase-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/metabase/agentic-access/metabase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metabase-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/metabase/security/metabase-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/metabase-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/metabase/security/metabase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metabase-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/metabase/authentication/metabase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metabase-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/metabase
- group: company
  title: ''
  type: Website
  url: https://www.metabase.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.metabase.com/docs/latest
- group: company
  title: ''
  type: Blog
  url: https://www.metabase.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.metabase.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/metabase/metabase
- group: start
  title: ''
  type: Login
  url: https://store.metabase.com/login
- group: start
  title: ''
  type: Signup
  url: https://www.metabase.com/start
- group: operate
  title: ''
  type: Support
  url: https://www.metabase.com/help
- group: other
  title: ''
  type: SelfHosting
  url: https://www.metabase.com/docs/latest/installation-and-operation/installing-metabase
- group: operate
  title: ''
  type: Community
  url: https://discourse.metabase.com
- group: build
  title: ''
  type: Integrations
  url: https://www.metabase.com/partners/
- group: other
  href: https://artifacts.apis.io/metabase/compliance/metabase-compliance.yml
  title: ''
  type: Attestations
  url: compliance/metabase-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/metabase/agent-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/metabase/persistent-agent
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/metabase/metabase-codex-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/metabase/metabase-cursor-plugin
created: '2026-03-26'
description: Metabase is an open source business intelligence and analytics platform that enables teams to explore data, build interactive dashboards, and ask questions about their data without writing SQL.
finops:
- has_sources: false
  method: generated
  name: Metabase Finops
  primary_unit: request
  service_category: API
  slug: metabase-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metabase.png
layout: provider
modified: '2026-05-19'
name: Metabase
nav: Providers
network: true
overview: 'Metabase publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Cards API, Collections API, Dashboards API, and 7 more. Tagged areas include Metabase, Analytics, Business Intelligence, Dashboards, and Data Visualization.


  The Metabase catalog on APIs.io includes 1 Spectral governance ruleset.


  Metabase''s developer surface includes authentication, documentation, engineering blog, pricing, GitHub presence, signup flow, support, and 18 more developer resources.'
plans:
- name: Metabase Plans Pricing
  plan_count: 3
  slug: metabase-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 5
  name: Metabase Rate Limits
  slug: metabase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Metabase API Rules
  rule_count: 58
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 1
  slug: metabase-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.32
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.5
    catalog_earned_first_party: 0.0
    catalog_gap: 77.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 13.6
    contract_quality: 47.0
    developer_ergonomics: 52.8
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/metabase/metabase-2026-06-20T185245.png
security:
- kind: authentication
  name: Metabase Authentication
  slug: metabase-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Metabase Domain Security
  slug: metabase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Metabase Trust Center
  slug: metabase-trust-center
  summary_line: SOC 2, GDPR
slug: metabase
tags:
- Metabase
- Analytics
- Business Intelligence
- Dashboards
- Data Visualization
- Open Source
- SQL
website: https://www.metabase.com
---
