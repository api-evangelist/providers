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
- acting_count: 3
  human_in_the_loop: 0
  name: Pollfish Agentic Access
  operation_count: 17
  slug: pollfish-agentic-access
  summary_line: 17 operations · 3 acting
api_count: 1
apis:
- baseURL: https://www.pollfish.com/api/public/v2
  baseurl_source: declared
  description: Publisher app / placement management (Dashboard API).
  name: Pollfish Apps API
  slug: pollfish-apps-api
- baseURL: https://www.pollfish.com/api/public/v2
  baseurl_source: declared
  description: Respondent demographic profiles.
  name: Pollfish Demographics API
  slug: pollfish-demographics-api
- baseURL: https://www.pollfish.com/api/public/v2
  baseurl_source: declared
  description: Per-user survey logs and disqualification reasons.
  name: Pollfish Logs API
  slug: pollfish-logs-api
- baseURL: https://www.pollfish.com/api/public/v2
  baseurl_source: declared
  description: Survey-serving performance metrics.
  name: Pollfish Performance API
  slug: pollfish-performance-api
- baseURL: https://www.pollfish.com/api/public/v2
  baseurl_source: declared
  description: Revenue reporting per provider and per country.
  name: Pollfish Revenue API
  slug: pollfish-revenue-api
- baseURL: https://www.pollfish.com/api/public/v2
  baseurl_source: declared
  description: Device register, offerwall, and survey rendering.
  name: Pollfish Survey Distribution API
  slug: pollfish-survey-distribution-api
artifact_total: 20
collections:
- collection_type: open
  name: Pollfish Apps API
  slug: open-pollfish-apps-api
- collection_type: open
  name: Pollfish Apps Demographics API
  slug: open-pollfish-demographics-api
- collection_type: open
  name: Pollfish Apps Logs API
  slug: open-pollfish-logs-api
- collection_type: open
  name: Pollfish Apps Performance API
  slug: open-pollfish-performance-api
- collection_type: open
  name: Pollfish Apps Revenue API
  slug: open-pollfish-revenue-api
- collection_type: open
  name: Pollfish Apps Survey Distribution API
  slug: open-pollfish-survey-distribution-api
- collection_type: open
  name: Pollfish API
  slug: open-pollfish
common:
- group: agent
  href: https://artifacts.apis.io/pollfish/agentic-access/pollfish-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pollfish-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pollfish/security/pollfish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pollfish-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pollfish/authentication/pollfish-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pollfish-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pollfish
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pollfish
- group: company
  title: ''
  type: Website
  url: https://www.pollfish.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.pollfish.com/docs
- group: commercial
  href: https://artifacts.apis.io/pollfish/plans/pollfish-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pollfish-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pollfish/rate-limits/pollfish-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pollfish-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pollfish/finops/pollfish-finops.yml
  title: ''
  type: FinOps
  url: finops/pollfish-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pollfish.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.pollfish.com/blog/
created: '2026-07-04'
description: Pollfish is a mobile-first survey and market research platform, owned by Prodege LLC. It lets researchers reach real respondents inside mobile apps and websites and lets app publishers monetize their audience by serving Pollfish (and mediated third-party) surveys as rewarded ads or an offerwall. Pollfish exposes a REST Dashboard API on https://www.pollfish.com for managing publisher apps and pulling performance, revenue, demographic, and user-log analytics (HTTP Basic Auth), plus a survey-serving / offerwall API on https://wss.pollfish.com for requesting and rendering surveys, and server-to-server postback callbacks for survey-completion and eligibility events. Survey creation and audience targeting for researchers are done through the Pollfish dashboard and are not exposed as a documented public REST API.
finops:
- has_sources: true
  method: generated
  name: Pollfish Finops
  primary_unit: ''
  service_category: Market Research and Survey Monetization
  slug: pollfish-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pollfish.png
layout: provider
modified: '2026-07-04'
name: Pollfish
nav: Providers
network: true
overview: 'Pollfish publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Apps API, Demographics API, Logs API, and 3 more. Tagged areas include Surveys, Market Research, Mobile, Monetization, and Offerwall.


  The Pollfish catalog on APIs.io includes 1 Spectral governance ruleset.


  Pollfish''s developer surface includes authentication, documentation, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Pollfish Plans Pricing
  plan_count: 4
  slug: pollfish-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 5
  name: Pollfish Rate Limits
  slug: pollfish-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Pollfish API Rules
  rule_count: 70
  severity_counts:
    error: 62
    hint: 0
    info: 4
    warn: 4
  slug: pollfish-rules
score:
  band: thin
  composite: 30.2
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
    base: 32.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.16
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 57.9
    developer_ergonomics: 24.4
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 30.2
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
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
screenshot: https://apis.io/screenshots/pollfish/pollfish-2026-09-02T151652.png
security:
- kind: authentication
  name: Pollfish Authentication
  slug: pollfish-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Pollfish Domain Security
  slug: pollfish-domain-security
  summary_line: TLSv1.3 · DMARC
slug: pollfish
tags:
- Surveys
- Market Research
- Mobile
- Monetization
- Offerwall
- Rewarded Ads
- Prodege
website: https://www.pollfish.com
---
