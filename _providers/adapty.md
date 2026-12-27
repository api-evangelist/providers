---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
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
  score: 25.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: Adapty Agentic Access
  operation_count: 12
  slug: adapty-agentic-access
  summary_line: 12 operations · 9 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Outbound webhooks that POST subscription lifecycle events (trial start, subscription started, renewed, billing issue, refund, access-level granted/revoked) to your endpoint in near real time for downs
  name: Adapty Webhooks
  slug: adapty-webhooks
- baseURL: https://api.adapty.io/api/v2/server-side-api
  baseurl_source: declared
  description: Grant and revoke access levels (entitlements) directly.
  name: Adapty Access Levels API
  slug: adapty-access-levels-api
- baseURL: https://api.adapty.io/api/v2/server-side-api
  baseurl_source: declared
  description: Attach third-party integration identifiers to a profile.
  name: Adapty Integrations API
  slug: adapty-integrations-api
- baseURL: https://api.adapty.io/api/v2/server-side-api
  baseurl_source: declared
  description: Read and update paywalls and their products.
  name: Adapty Paywalls API
  slug: adapty-paywalls-api
- baseURL: https://api.adapty.io/api/v2/server-side-api
  baseurl_source: declared
  description: Get, create, update, and delete end-user profiles.
  name: Adapty Profiles API
  slug: adapty-profiles-api
- baseURL: https://api.adapty.io/api/v2/server-side-api
  baseurl_source: declared
  description: Set transactions and validate store/Stripe purchases.
  name: Adapty Purchases API
  slug: adapty-purchases-api
artifact_total: 19
collections:
- collection_type: open
  name: Adapty Server-Side Access Levels API
  slug: open-adapty-access-levels-api
- collection_type: open
  name: Adapty Server-Side Access Levels Integrations API
  slug: open-adapty-integrations-api
- collection_type: open
  name: Adapty Server-Side Access Levels Paywalls API
  slug: open-adapty-paywalls-api
- collection_type: open
  name: Adapty Server-Side Access Levels Profiles API
  slug: open-adapty-profiles-api
- collection_type: open
  name: Adapty Server-Side Access Levels Purchases API
  slug: open-adapty-purchases-api
- collection_type: open
  name: Adapty Server-Side API
  slug: open-adapty
common:
- group: company
  title: ''
  type: Blog
  url: https://adapty.io/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://adapty.io/blog/atom.xml
- group: other
  href: https://artifacts.apis.io/adapty/capabilities/adapty-capability-edges.yml
  title: Adapty Business Capability Map
  type: CapabilityMap
  url: capabilities/adapty-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adapty/agentic-access/adapty-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adapty-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/adapty/security/adapty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adapty-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/adapty/authentication/adapty-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adapty-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adaptyteam
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adapty-io
- group: company
  title: ''
  type: Website
  url: https://adapty.io/
- group: docs
  title: ''
  type: Documentation
  url: https://adapty.io/docs
- group: commercial
  href: https://artifacts.apis.io/adapty/plans/adapty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adapty-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/adapty/rate-limits/adapty-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/adapty-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/adapty/finops/adapty-finops.yml
  title: ''
  type: FinOps
  url: finops/adapty-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://adapty.io/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adaptyteam/adapty-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adaptyteam/apple-ads-cli
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adaptyteam/AdaptySDK-Unity
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adaptyteam/AdaptySDK-Capacitor
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/adaptyteam/apple-ads-benchmarks
created: '2026-07-01'
description: Adapty is a mobile in-app subscription platform for iOS, Android, Flutter, React Native, and Unity apps. Its core is a client SDK for paywalls, A/B testing, remote config, and server-side receipt validation, backed by a supporting Server-Side REST API for programmatically managing profiles, purchases and transactions, access levels (entitlements), and paywalls, plus webhooks and integrations for streaming subscription events to downstream analytics and marketing tools.
finops:
- has_sources: true
  method: generated
  name: Adapty Finops
  primary_unit: ''
  service_category: Analytics and Monetization
  slug: adapty-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adapty.png
layout: provider
modified: '2026-10-06'
name: Adapty
nav: Providers
network: true
overview: 'Adapty publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Access Levels API, Integrations API, Paywalls API, and 3 more. Tagged areas include Mobile, Subscription, In-App Purchases, Paywalls, and Analytics.


  The Adapty catalog on APIs.io includes 1 Spectral governance ruleset.


  Adapty''s developer surface includes engineering blog, authentication, documentation, and 16 more developer resources.'
plans:
- name: Adapty Plans Pricing
  plan_count: 3
  slug: adapty-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 4
  name: Adapty Rate Limits
  slug: adapty-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Adapty API Rules
  rule_count: 66
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 1
  slug: adapty-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.78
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
    contract_quality: 56.4
    developer_ergonomics: 37.7
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 31.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
    score: 0.0
screenshot: https://apis.io/screenshots/adapty/adapty-2026-07-25T181605.png
security:
- kind: authentication
  name: Adapty Authentication
  slug: adapty-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Adapty Domain Security
  slug: adapty-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adapty
tags:
- Mobile
- Subscription
- In-App Purchases
- Paywalls
- Analytics
website: https://adapty.io/
---
