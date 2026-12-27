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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: Donately Agentic Access
  operation_count: 22
  slug: donately-agentic-access
  summary_line: 22 operations · 10 acting
api_count: 1
apis:
- baseURL: https://api.donately.com/v2
  baseurl_source: declared
  description: The organizations a token has access to.
  name: Donately Accounts API
  slug: donately-accounts-api
- baseURL: https://api.donately.com/v2
  baseurl_source: declared
  description: Fundraising pages with goals and settings.
  name: Donately Campaigns API
  slug: donately-campaigns-api
- baseURL: https://api.donately.com/v2
  baseurl_source: declared
  description: One-time and recurring gifts.
  name: Donately Donations API
  slug: donately-donations-api
- baseURL: https://api.donately.com/v2
  baseurl_source: declared
  description: Peer-to-peer fundraising pages under a campaign.
  name: Donately Fundraisers API
  slug: donately-fundraisers-api
- baseURL: https://api.donately.com/v2
  baseurl_source: declared
  description: Donors and contacts.
  name: Donately People API
  slug: donately-people-api
- baseURL: https://api.donately.com/v2
  baseurl_source: declared
  description: Recurring donation schedules.
  name: Donately Subscriptions API
  slug: donately-subscriptions-api
artifact_total: 20
collections:
- collection_type: open
  name: Donately Accounts API
  slug: open-donately-accounts-api
- collection_type: open
  name: Donately Accounts Campaigns API
  slug: open-donately-campaigns-api
- collection_type: open
  name: Donately Accounts Donations API
  slug: open-donately-donations-api
- collection_type: open
  name: Donately Accounts Fundraisers API
  slug: open-donately-fundraisers-api
- collection_type: open
  name: Donately Accounts People API
  slug: open-donately-people-api
- collection_type: open
  name: Donately Accounts Subscriptions API
  slug: open-donately-subscriptions-api
- collection_type: open
  name: Donately API
  slug: open-donately
common:
- group: company
  title: ''
  type: Blog
  url: https://www.donately.com/blog
- group: other
  href: https://artifacts.apis.io/donately/capabilities/donately-capability-edges.yml
  title: Donately Business Capability Map
  type: CapabilityMap
  url: capabilities/donately-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/donately/agentic-access/donately-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/donately-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/donately/security/donately-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/donately-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/donately/authentication/donately-authentication.yml
  title: ''
  type: Authentication
  url: authentication/donately-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/donately
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/donately
- group: company
  title: ''
  type: Website
  url: https://www.donately.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.donately.com/
- group: commercial
  href: https://artifacts.apis.io/donately/plans/donately-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/donately-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/donately/rate-limits/donately-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/donately-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/donately/finops/donately-finops.yml
  title: ''
  type: FinOps
  url: finops/donately-finops.yml
created: '2026-07-05'
description: Donately is an online donation and fundraising platform for nonprofits, churches, and businesses, offering embeddable donation forms, campaign and peer-to-peer fundraising pages, recurring giving, and donor management. Its REST API (base https://api.donately.com/v2, version 2019-03-15) exposes accounts, campaigns, donations, recurring subscriptions, people (donors), fundraisers, forms, and webhooks, authenticated with an API token via HTTP Basic Auth. Donately charges a platform fee (4%, 2%, or 0% prepaid) on top of Stripe/PayPal payment processing.
finops:
- has_sources: true
  method: generated
  name: Donately Finops
  primary_unit: ''
  service_category: Fundraising and Payments
  slug: donately-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/donately.png
layout: provider
modified: '2026-10-06'
name: Donately
nav: Providers
network: true
overview: 'Donately publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Campaigns API, Donations API, and 3 more. Tagged areas include Fundraising, Donations, Non-Profit, Payments, and Donor Management.


  The Donately catalog on APIs.io includes 1 Spectral governance ruleset.


  Donately''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: Donately Plans Pricing
  plan_count: 3
  slug: donately-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Donately Rate Limits
  slug: donately-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Donately API Rules
  rule_count: 56
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 3
  slug: donately-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.71
      facet: regulatory
      mean: 19.5
      score: 8.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.03
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 60.1
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/donately/donately-2026-07-25T212248.png
security:
- kind: authentication
  name: Donately Authentication
  slug: donately-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Donately Domain Security
  slug: donately-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: donately
tags:
- Fundraising
- Donations
- Non-Profit
- Payments
- Donor Management
- Recurring Giving
website: https://www.donately.com
---
