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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
  score: 51.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Bonusly Agentic Access
  operation_count: 31
  slug: bonusly-agentic-access
  summary_line: 31 operations · 12 acting
api_count: 1
apis:
- baseURL: https://bonus.ly/api/v1
  baseurl_source: declared
  description: Snapshots and lists of recognition activity for reporting.
  name: Bonusly Analytics API
  slug: bonusly-analytics-api
- baseURL: https://bonus.ly/api/v1
  baseurl_source: declared
  description: Peer-to-peer recognition posts that carry points.
  name: Bonusly Bonuses API
  slug: bonusly-bonuses-api
- baseURL: https://bonus.ly/api/v1
  baseurl_source: declared
  description: Company-level settings and achievements.
  name: Bonusly Company API
  slug: bonusly-company-api
- baseURL: https://bonus.ly/api/v1
  baseurl_source: declared
  description: Conversions of earned points into rewards.
  name: Bonusly Redemptions API
  slug: bonusly-redemptions-api
- baseURL: https://bonus.ly/api/v1
  baseurl_source: declared
  description: The catalog of gift cards, donations, and custom rewards.
  name: Bonusly Rewards API
  slug: bonusly-rewards-api
- baseURL: https://bonus.ly/api/v1
  baseurl_source: declared
  description: Company members who give and receive recognition.
  name: Bonusly Users API
  slug: bonusly-users-api
artifact_total: 21
collections:
- collection_type: open
  name: Bonusly Analytics API
  slug: open-bonusly-analytics-api
- collection_type: open
  name: Bonusly Analytics Bonuses API
  slug: open-bonusly-bonuses-api
- collection_type: open
  name: Bonusly Analytics Company API
  slug: open-bonusly-company-api
- collection_type: open
  name: Bonusly Analytics Redemptions API
  slug: open-bonusly-redemptions-api
- collection_type: open
  name: Bonusly Analytics Rewards API
  slug: open-bonusly-rewards-api
- collection_type: open
  name: Bonusly Analytics Users API
  slug: open-bonusly-users-api
- collection_type: open
  name: Bonusly API
  slug: open-bonusly
common:
- group: other
  href: https://artifacts.apis.io/bonusly/capabilities/bonusly-capability-edges.yml
  title: Bonusly Business Capability Map
  type: CapabilityMap
  url: capabilities/bonusly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bonusly/agentic-access/bonusly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bonusly-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bonusly/security/bonusly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bonusly-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bonusly/authentication/bonusly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bonusly-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bonusly
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bonusly
- group: company
  title: ''
  type: Website
  url: https://bonusly.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bonus.ly/
- group: commercial
  href: https://artifacts.apis.io/bonusly/plans/bonusly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bonusly-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bonusly/rate-limits/bonusly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bonusly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/bonusly/finops/bonusly-finops.yml
  title: ''
  type: FinOps
  url: finops/bonusly-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://bonusly.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bonusly/bonusly-claude-plugin
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/bonusly/thingie
created: '2026-07-10'
description: Bonusly is an employee recognition and rewards platform that lets coworkers give each other small, frequent, public bonuses tied to company values, which recipients redeem for gift cards, custom rewards, donations, and more. The Bonusly REST API (base https://bonus.ly/api/v1) exposes the same surface the product is built on - bonuses, users, the reward catalog, redemptions, awards, company settings, and analytics - authenticated with a Bearer personal access token. API access is available on paid plans; tokens are minted by admins with fine-grained read / write / administer scopes.
finops:
- has_sources: true
  method: generated
  name: Bonusly Finops
  primary_unit: ''
  service_category: HR and Employee Engagement
  slug: bonusly-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bonusly.png
layout: provider
mcp_servers:
- description: Remote MCP server at bonus.ly over HTTP.
  name: Bonusly MCP Server
  slug: bonusly
modified: '2026-07-10'
name: Bonusly
nav: Providers
network: true
overview: 'Bonusly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Bonuses API, Company API, and 3 more. Tagged areas include Employee Recognition, Rewards, Employee Engagement, Human Resources, and Company Culture.


  The Bonusly catalog on APIs.io includes 1 Spectral governance ruleset.


  Bonusly''s developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Bonusly Plans Pricing
  plan_count: 4
  slug: bonusly-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 3
  name: Bonusly Rate Limits
  slug: bonusly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Bonusly API Rules
  rule_count: 61
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 5
  slug: bonusly-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.49
      facet: regulatory
      mean: 18.8
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.36
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 57.8
    developer_ergonomics: 30.7
    discoverability: 75.0
    operational_transparency: 11.9
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/bonusly/bonusly-2026-07-25T203601.png
security:
- kind: authentication
  name: Bonusly Authentication
  slug: bonusly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bonusly Domain Security
  slug: bonusly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bonusly
tags:
- Employee Recognition
- Rewards
- Employee Engagement
- Human Resources
- Company Culture
- Bonuses
- Loyalty & Incentives
website: https://bonusly.com
---
