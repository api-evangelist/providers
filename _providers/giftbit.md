---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Giftbit Agentic Access
  operation_count: 17
  slug: giftbit-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.giftbit.com/papi/v1
  baseurl_source: declared
  description: Browse available reward brands and catalogs
  name: Giftbit Brands API
  slug: giftbit-brands-api
- baseURL: https://api.giftbit.com/papi/v1
  baseurl_source: declared
  description: Create and manage email reward orders
  name: Giftbit Campaigns API
  slug: giftbit-campaigns-api
- baseURL: https://api.giftbit.com/papi/v1
  baseurl_source: declared
  description: Create direct link reward orders
  name: Giftbit Direct Links API
  slug: giftbit-direct-links-api
- baseURL: https://api.giftbit.com/papi/v1
  baseurl_source: declared
  description: Create in-app embedded reward orders
  name: Giftbit Embedded Rewards API
  slug: giftbit-embedded-rewards-api
- baseURL: https://api.giftbit.com/papi/v1
  baseurl_source: declared
  description: Manage account balance and credit card funding
  name: Giftbit Funds API
  slug: giftbit-funds-api
- baseURL: https://api.giftbit.com/papi/v1
  baseurl_source: declared
  description: Health check and authentication test
  name: Giftbit Ping API
  slug: giftbit-ping-api
- baseURL: https://api.giftbit.com/papi/v1
  baseurl_source: declared
  description: List supported geographical regions
  name: Giftbit Regions API
  slug: giftbit-regions-api
- baseURL: https://api.giftbit.com/papi/v1
  baseurl_source: declared
  description: List, retrieve, resend, or cancel individual rewards
  name: Giftbit Rewards API
  slug: giftbit-rewards-api
- baseURL: https://api.giftbit.com/papi/v1
  baseurl_source: declared
  description: Create shortlink reward orders
  name: Giftbit Short Links API
  slug: giftbit-short-links-api
artifact_total: 35
collections:
- collection_type: open
  name: Giftbit Brands API
  slug: open-giftbit-brands-api
- collection_type: open
  name: Giftbit Brands Campaigns API
  slug: open-giftbit-campaigns-api
- collection_type: open
  name: Giftbit Brands Direct Links API
  slug: open-giftbit-direct-links-api
- collection_type: open
  name: Giftbit Brands Embedded Rewards API
  slug: open-giftbit-embedded-rewards-api
- collection_type: open
  name: Giftbit Brands Funds API
  slug: open-giftbit-funds-api
- collection_type: open
  name: Giftbit Brands Ping API
  slug: open-giftbit-ping-api
- collection_type: open
  name: Giftbit Brands Regions API
  slug: open-giftbit-regions-api
- collection_type: open
  name: Giftbit Brands Rewards API
  slug: open-giftbit-rewards-api
- collection_type: open
  name: Giftbit Brands Shortlinks API
  slug: open-giftbit-shortlinks-api
common:
- group: other
  href: https://artifacts.apis.io/giftbit/capabilities/giftbit-capability-edges.yml
  title: Giftbit Business Capability Map
  type: CapabilityMap
  url: capabilities/giftbit-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/giftbit/agentic-access/giftbit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/giftbit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/giftbit/security/giftbit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/giftbit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/giftbit/security/giftbit-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/giftbit-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/giftbit/security/giftbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giftbit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/giftbit/authentication/giftbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/giftbit-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.giftbit.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.giftbit.com/api-documentation
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Giftbit
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/giftbit
- group: company
  title: ''
  type: Blog
  url: https://www.giftbit.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.giftbit.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.giftbit.com/
- group: other
  title: ''
  type: X
  url: https://x.com/giftbit
- group: commercial
  href: https://artifacts.apis.io/giftbit/plans/giftbit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/giftbit-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/giftbit/rate-limits/giftbit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/giftbit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/giftbit/finops/giftbit-finops.yml
  title: ''
  type: FinOps
  url: finops/giftbit-finops.yml
- group: other
  href: https://artifacts.apis.io/giftbit/compliance/giftbit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/giftbit-compliance.yml
created: '2026-06-13'
description: Giftbit is a gift card and digital reward platform with a REST API for distributing digital gift cards, managing reward campaigns, tracking redemptions, and accessing a marketplace of 1,500+ brand integrations across 40+ countries. The API enables businesses to send single-brand or multi-brand rewards via email delivery, shortlinks, direct links, or in-app embeds, with no platform subscription fees — paying only the face value of rewards sent.
examples:
- key_count: 5
  name: Create Email Order
  slug: create-email-order
- key_count: 3
  name: Create Embedded Reward
  slug: create-embedded-reward
- key_count: 3
  name: Funds Response
  slug: funds-response
- key_count: 3
  name: Reward Response
  slug: reward-response
finops:
- has_sources: false
  method: generated
  name: Giftbit Finops
  primary_unit: ''
  service_category: ''
  slug: giftbit-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/giftbit.png
json_schemas:
- name: Campaign
  property_count: 8
  slug: campaign
- name: Contact
  property_count: 3
  slug: contact
- name: Reward
  property_count: 13
  slug: reward
jsonld:
- class_count: 5
  name: Giftbit Context
  property_count: 42
  slug: giftbit-context
layout: provider
modified: '2026-06-13'
name: Giftbit
nav: Providers
network: true
overview: 'Giftbit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Brands API, Campaigns API, Direct Links API, and 6 more. Tagged areas include Gift Cards, Digital Rewards, Incentives, Payments, and Reward Distribution.


  The Giftbit catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Giftbit''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Giftbit Plans Pricing
  plan_count: 1
  slug: giftbit-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Giftbit Rate Limits
  slug: giftbit-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Giftbit — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: giftbit-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 19.5
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.33
  coverage:
    artifact_dirs: 22
    catalog_earned: 53.3
    catalog_earned_first_party: 0.0
    catalog_gap: 61.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 9.8
    contract_quality: 65.0
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 40.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/giftbit/giftbit-2026-06-20T181826.png
security:
- kind: authentication
  name: Giftbit Authentication
  slug: giftbit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Giftbit Domain Security
  slug: giftbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Giftbit Vulnerability Disclosure
  slug: giftbit-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Giftbit Trust Center
  slug: giftbit-trust-center
  summary_line: SOC 2, GDPR
slug: giftbit
tags:
- Gift Cards
- Digital Rewards
- Incentives
- Payments
- Reward Distribution
- Prepaid Cards
- Loyalty
- Loyalty & Incentives
website: https://www.giftbit.com
---
