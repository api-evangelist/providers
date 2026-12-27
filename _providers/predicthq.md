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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PredictHQ Agentic Access
  operation_count: 5
  slug: predicthq-agentic-access
  summary_line: 5 operations
api_count: 4
apis:
- baseURL: https://api.predicthq.com/v1
  baseurl_source: spec
  description: The Events API from PredictHQ — 2 operation(s) for events.
  name: PredictHQ Events API
  slug: predicthq-events-api
- baseURL: https://api.predicthq.com/v1
  baseurl_source: spec
  description: The Features API from PredictHQ — 1 operation(s) for features.
  name: PredictHQ Features API
  slug: predicthq-features-api
- baseURL: https://api.predicthq.com/v1
  baseurl_source: spec
  description: The Places API from PredictHQ — 1 operation(s) for places.
  name: PredictHQ Places API
  slug: predicthq-places-api
- baseURL: https://api.predicthq.com/v1
  baseurl_source: spec
  description: The Suggested Radius API from PredictHQ — 1 operation(s) for suggested radius.
  name: PredictHQ Suggested Radius API
  slug: predicthq-suggested-radius-api
artifact_total: 17
collections:
- collection_type: open
  name: PredictHQ Events API
  slug: open-predicthq-events-api
- collection_type: open
  name: PredictHQ Events Features API
  slug: open-predicthq-features-api
- collection_type: open
  name: PredictHQ Events Places API
  slug: open-predicthq-places-api
- collection_type: open
  name: PredictHQ Events Suggested Radius API
  slug: open-predicthq-suggested-radius-api
- collection_type: open
  name: PredictHQ API
  slug: open-predicthq
common:
- group: other
  href: https://artifacts.apis.io/predicthq/capabilities/predicthq-capability-edges.yml
  title: PredictHQ Business Capability Map
  type: CapabilityMap
  url: capabilities/predicthq-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/predicthq/plans/predicthq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/predicthq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/predicthq/rate-limits/predicthq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/predicthq-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/predicthq/finops/predicthq-finops.yml
  title: ''
  type: FinOps
  url: finops/predicthq-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.predicthq.com/
- group: agent
  href: https://artifacts.apis.io/predicthq/agentic-access/predicthq-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/predicthq-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/predicthq/security/predicthq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/predicthq-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/predicthq/authentication/predicthq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/predicthq-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/predicthq
- group: start
  title: ''
  type: Portal
  url: https://www.predicthq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.predicthq.com/
- group: start
  title: ''
  type: Signup
  url: https://control.predicthq.com/signup
- group: start
  title: ''
  type: Login
  url: https://control.predicthq.com/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.predicthq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.predicthq.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.predicthq.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.predicthq.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.predicthq.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.predicthq.com/legal/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.predicthq.com/legal/data-security-and-availability
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/predicthq
- group: build
  title: ''
  type: Integrations
  url: https://www.predicthq.com/partners
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.predicthq.com/llms.txt
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/predicthq/agent-skills
created: '2025-02-24'
description: PredictHQ is an AI-powered demand intelligence platform that predicts the impact of real-world events on business demand. The PredictHQ API delivers structured, deduplicated event data, machine learning features, demand forecasts, and impact analytics across categories such as concerts, sports, conferences, public holidays, school terms, severe weather, and more, helping enterprises make smarter decisions about staffing, inventory, pricing, and marketing.
finops:
- has_sources: false
  method: generated
  name: PredictHQ Finops
  primary_unit: request
  service_category: API
  slug: predicthq-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/predicthq.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.predicthq.com over HTTP.
  name: PredictHQ MCP Server
  slug: predicthq
modified: '2026-05-19'
name: PredictHQ
nav: Providers
network: true
overview: 'PredictHQ is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Events API, Features API, Places API, and 1 more. Tagged areas include Demand Intelligence, Event, Forecasting, Machine Learning, and Real-World Events.


  The PredictHQ catalog on APIs.io includes 1 Spectral governance ruleset.


  PredictHQ''s developer surface includes authentication, developer portal, documentation, signup flow, pricing, engineering blog, support, and 17 more developer resources.'
plans:
- name: PredictHQ Plans Pricing
  plan_count: 3
  slug: predicthq-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 5
  name: PredictHQ Rate Limits
  slug: predicthq-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: PredictHQ API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: predicthq-rules
score:
  band: developing
  composite: 40.3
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
    base: 41.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 56.0
    developer_ergonomics: 55.1
    discoverability: 71.7
    operational_transparency: 19.0
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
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
screenshot: https://apis.io/screenshots/predicthq/predicthq-2026-06-20T192049.png
security:
- kind: authentication
  name: PredictHQ Authentication
  slug: predicthq-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PredictHQ Domain Security
  slug: predicthq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: predicthq
tags:
- Demand Intelligence
- Event
- Forecasting
- Machine Learning
- Real-World Events
website: https://www.predicthq.com/
---
