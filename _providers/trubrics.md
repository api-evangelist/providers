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
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 22.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Trubrics Agentic Access
  operation_count: 2
  slug: trubrics-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.trubrics.com/api/ingestion
  baseurl_source: declared
  description: The Events API from Trubrics — 1 operation(s) for events.
  name: Trubrics Events API
  slug: trubrics-events-api
- baseURL: https://app.trubrics.com/api/ingestion
  baseurl_source: declared
  description: The LLM Events API from Trubrics — 1 operation(s) for llm events.
  name: Trubrics LLM Events API
  slug: trubrics-llm-events-api
artifact_total: 12
collections:
- collection_type: open
  name: Trubrics Ingestion Events API
  slug: open-trubrics-events-api
- collection_type: open
  name: Trubrics Ingestion Events LLM Events API
  slug: open-trubrics-llm-events-api
- collection_type: open
  name: Trubrics Ingestion API
  slug: open-trubrics
common:
- group: other
  href: https://artifacts.apis.io/trubrics/capabilities/trubrics-capability-edges.yml
  title: Trubrics Business Capability Map
  type: CapabilityMap
  url: capabilities/trubrics-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trubrics/agentic-access/trubrics-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trubrics-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trubrics/security/trubrics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trubrics-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trubrics/authentication/trubrics-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trubrics-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/trubrics
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trubrics
- group: company
  title: ''
  type: Website
  url: https://www.trubrics.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trubrics.com
- group: commercial
  href: https://artifacts.apis.io/trubrics/plans/trubrics-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trubrics-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trubrics/rate-limits/trubrics-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trubrics-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trubrics/finops/trubrics-finops.yml
  title: ''
  type: FinOps
  url: finops/trubrics-finops.yml
created: '2026-06-20'
description: Trubrics is a product analytics platform for AI and LLM applications. It captures user and AI events together - prompts, generations, feedback, sign ups and conversions - through JavaScript and Python SDKs and a public HTTP ingestion API, then surfaces them as product analytics for understanding adoption, quality, and cost of AI features.
finops:
- has_sources: true
  method: generated
  name: Trubrics Finops
  primary_unit: ''
  service_category: Analytics
  slug: trubrics-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trubrics.png
layout: provider
modified: '2026-06-20'
name: Trubrics
nav: Providers
network: true
overview: 'Trubrics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Events API and LLM Events API. Tagged areas include Artificial Intelligence, LLM, Product Analytics, Event Tracking, and Feedback.


  The Trubrics catalog on APIs.io includes 1 Spectral governance ruleset.


  Trubrics'' developer surface includes authentication, documentation, and 9 more developer resources.'
plans:
- name: Trubrics Plans Pricing
  plan_count: 3
  slug: trubrics-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 4
  name: Trubrics Rate Limits
  slug: trubrics-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Trubrics API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: trubrics-rules
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 15.1
      score: 6.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 57.3
    developer_ergonomics: 12.8
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 25.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/trubrics/trubrics-2026-06-20T195747.png
security:
- kind: authentication
  name: Trubrics Authentication
  slug: trubrics-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Trubrics Domain Security
  slug: trubrics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trubrics
tags:
- Artificial Intelligence
- LLM
- Product Analytics
- Event Tracking
- Feedback
website: https://www.trubrics.com
---
