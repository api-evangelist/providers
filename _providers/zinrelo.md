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
  - '{''url'': ''https://www.zinrelo.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.trueloyal.com/ — a different registrable domain (zinrelo.com -> trueloyal.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: true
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
    error_semantics: verified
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Zinrelo Agentic Access
  operation_count: 22
  slug: zinrelo-agentic-access
  summary_line: 22 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.zinrelo.com
  baseurl_source: declared
  description: Retrieve webhook event details by event ID.
  name: Zinrelo Events API
  slug: zinrelo-events-api
- baseURL: https://api.zinrelo.com
  baseurl_source: declared
  description: Enroll, retrieve, update, block, and manage loyalty program members.
  name: Zinrelo Members API
  slug: zinrelo-members-api
- baseURL: https://api.zinrelo.com
  baseurl_source: declared
  description: Award, deduct, and manage member point balances.
  name: Zinrelo Points API
  slug: zinrelo-points-api
- baseURL: https://api.zinrelo.com
  baseurl_source: declared
  description: Redeem points for rewards and list a member's redemptions.
  name: Zinrelo Redemptions API
  slug: zinrelo-redemptions-api
- baseURL: https://api.zinrelo.com
  baseurl_source: declared
  description: List and retrieve the rewards a program offers.
  name: Zinrelo Rewards API
  slug: zinrelo-rewards-api
- baseURL: https://api.zinrelo.com
  baseurl_source: declared
  description: Retrieve loyalty tier configuration and a member's next tier.
  name: Zinrelo Tiers API
  slug: zinrelo-tiers-api
- baseURL: https://api.zinrelo.com
  baseurl_source: declared
  description: Record purchases and returns and list loyalty transactions.
  name: Zinrelo Transactions API
  slug: zinrelo-transactions-api
artifact_total: 23
collections:
- collection_type: open
  name: Zinrelo Loyalty Events API
  slug: open-zinrelo-events-api
- collection_type: open
  name: Zinrelo Loyalty Events Members API
  slug: open-zinrelo-members-api
- collection_type: open
  name: Zinrelo Loyalty Events Points API
  slug: open-zinrelo-points-api
- collection_type: open
  name: Zinrelo Loyalty Events Redemptions API
  slug: open-zinrelo-redemptions-api
- collection_type: open
  name: Zinrelo Loyalty Events Rewards API
  slug: open-zinrelo-rewards-api
- collection_type: open
  name: Zinrelo Loyalty Events Tiers API
  slug: open-zinrelo-tiers-api
- collection_type: open
  name: Zinrelo Loyalty Events Transactions API
  slug: open-zinrelo-transactions-api
- collection_type: open
  name: Zinrelo Loyalty API
  slug: open-zinrelo
common:
- group: company
  title: ''
  type: Blog
  url: https://www.trueloyal.com/blog
- group: other
  href: https://artifacts.apis.io/zinrelo/capabilities/zinrelo-capability-edges.yml
  title: Zinrelo Business Capability Map
  type: CapabilityMap
  url: capabilities/zinrelo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/zinrelo/agentic-access/zinrelo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zinrelo-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/zinrelo/security/zinrelo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zinrelo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zinrelo/security/zinrelo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zinrelo-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/zinrelo/authentication/zinrelo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zinrelo-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/zinrelo
- group: company
  title: ''
  type: Website
  url: https://www.zinrelo.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.zinrelo.com/reference/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://zinrelo.github.io/slate/
- group: commercial
  href: https://artifacts.apis.io/zinrelo/plans/zinrelo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zinrelo-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/zinrelo/rate-limits/zinrelo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zinrelo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/zinrelo/finops/zinrelo-finops.yml
  title: ''
  type: FinOps
  url: finops/zinrelo-finops.yml
- group: other
  href: https://artifacts.apis.io/zinrelo/compliance/zinrelo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zinrelo-compliance.yml
created: '2026-07-10'
description: Zinrelo is an enterprise SaaS loyalty and rewards platform that helps brands run holistic loyalty programs spanning transactional, social, advocacy, engagement, behavioral, and emotional loyalty across web, mobile, and in-store channels. Its documented REST Loyalty API lets you enroll and manage members, award and deduct points, record purchases and returns, list rewards, and redeem points for rewards. Every request is authenticated with a partner-id and an api-key sent as HTTP headers, both provisioned to a Zinrelo account. The API reference is public, but obtaining API credentials requires a Zinrelo account; pricing is quote-based via sales. Zinrelo is rebranding to TrueLoyal, and some documentation now lives under trueloyal.com domains.
finops:
- has_sources: true
  method: generated
  name: Zinrelo Finops
  primary_unit: ''
  service_category: Marketing and Loyalty
  slug: zinrelo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zinrelo.png
layout: provider
modified: '2026-10-06'
name: Zinrelo
nav: Providers
network: true
overview: 'Zinrelo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Events API, Members API, Points API, and 4 more. Tagged areas include Loyalty, Rewards, Points, Customer Retention, and E-Commerce.


  The Zinrelo catalog on APIs.io includes 1 Spectral governance ruleset.


  Zinrelo''s developer surface includes engineering blog, authentication, documentation, API reference, and 10 more developer resources.'
plans:
- name: Zinrelo Plans Pricing
  plan_count: 3
  slug: zinrelo-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 2
  name: Zinrelo Rate Limits
  slug: zinrelo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Zinrelo API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: zinrelo-rules
score:
  band: thin
  composite: 32.1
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
    base: 33.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 55.2
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/zinrelo/zinrelo-2026-09-02T171754.png
security:
- kind: authentication
  name: Zinrelo Authentication
  slug: zinrelo-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Zinrelo Domain Security
  slug: zinrelo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zinrelo Trust Center
  slug: zinrelo-trust-center
  summary_line: SOC 2, HIPAA, GDPR
slug: zinrelo
tags:
- Loyalty
- Rewards
- Points
- Customer Retention
- E-Commerce
- Software-as-a-Service
- Loyalty & Incentives
website: https://www.zinrelo.com
---
