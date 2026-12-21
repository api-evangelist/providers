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
  - '{''url'': ''https://www.classy.org'', ''status'': 301, ''note'': ''declared website redirects to https://pro.gofundme.com/ — a different registrable domain (classy.org -> gofundme.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Classy Agentic Access
  operation_count: 51
  slug: classy-org-agentic-access
  summary_line: 51 operations · 21 acting
api_count: 1
apis:
- baseURL: https://api.classy.org/2.0
  baseurl_source: declared
  description: OAuth2 client credentials token exchange.
  name: Classy Authentication API
  slug: classy-org-authentication-api
- baseURL: https://api.classy.org/2.0
  baseurl_source: declared
  description: Donation forms, peer-to-peer, crowdfunding, and event campaigns.
  name: Classy Campaigns API
  slug: classy-org-campaigns-api
- baseURL: https://api.classy.org/2.0
  baseurl_source: declared
  description: Funds or programs donors can direct gifts toward.
  name: Classy Designations API
  slug: classy-org-designations-api
- baseURL: https://api.classy.org/2.0
  baseurl_source: declared
  description: Individual peer-to-peer fundraising pages under a campaign.
  name: Classy Fundraising Pages API
  slug: classy-org-fundraising-pages-api
- baseURL: https://api.classy.org/2.0
  baseurl_source: declared
  description: Teams and subteams of fundraising pages under a campaign.
  name: Classy Fundraising Teams API
  slug: classy-org-fundraising-teams-api
- baseURL: https://api.classy.org/2.0
  baseurl_source: declared
  description: The account behind a fundraiser, admin, or donor.
  name: Classy Members API
  slug: classy-org-members-api
- baseURL: https://api.classy.org/2.0
  baseurl_source: declared
  description: Nonprofit organization records and their nested collections.
  name: Classy Organizations API
  slug: classy-org-organizations-api
- baseURL: https://api.classy.org/2.0
  baseurl_source: declared
  description: Sustainer / recurring donation subscriptions.
  name: Classy Recurring Donation Plans API
  slug: classy-org-recurring-donation-plans-api
- baseURL: https://api.classy.org/2.0
  baseurl_source: declared
  description: Donor / CRM profile per organization.
  name: Classy Supporters API
  slug: classy-org-supporters-api
- baseURL: https://api.classy.org/2.0
  baseurl_source: declared
  description: Donations, ticket, and merchandise order transactions.
  name: Classy Transactions API
  slug: classy-org-transactions-api
artifact_total: 28
collections:
- collection_type: open
  name: Classy API (GoFundMe Pro) Authentication API
  slug: open-classy-org-authentication-api
- collection_type: open
  name: Classy API (GoFundMe Pro) Authentication Campaigns API
  slug: open-classy-org-campaigns-api
- collection_type: open
  name: Classy API (GoFundMe Pro) Authentication Designations API
  slug: open-classy-org-designations-api
- collection_type: open
  name: Classy API (GoFundMe Pro) Authentication Fundraising Pages API
  slug: open-classy-org-fundraising-pages-api
- collection_type: open
  name: Classy API (GoFundMe Pro) Authentication Fundraising Teams API
  slug: open-classy-org-fundraising-teams-api
- collection_type: open
  name: Classy API (GoFundMe Pro) Authentication Members API
  slug: open-classy-org-members-api
- collection_type: open
  name: Classy API (GoFundMe Pro) Authentication Organizations API
  slug: open-classy-org-organizations-api
- collection_type: open
  name: Classy API (GoFundMe Pro) Authentication Recurring Donation Plans API
  slug: open-classy-org-recurring-donation-plans-api
- collection_type: open
  name: Classy API (GoFundMe Pro) Authentication Supporters API
  slug: open-classy-org-supporters-api
- collection_type: open
  name: Classy API (GoFundMe Pro) Authentication Transactions API
  slug: open-classy-org-transactions-api
- collection_type: open
  name: Classy API (GoFundMe Pro)
  slug: open-classy-org
common:
- group: agent
  href: https://artifacts.apis.io/classy-org/agentic-access/classy-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/classy-org-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/classy-org/security/classy-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classy-org-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/classy-org/authentication/classy-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/classy-org-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/classy-org
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stayclassy
- group: company
  title: ''
  type: Website
  url: https://www.classy.org
- group: docs
  title: ''
  type: Documentation
  url: https://developers.gofundme.com/pro/docs
- group: commercial
  href: https://artifacts.apis.io/classy-org/plans/classy-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/classy-org-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/classy-org/rate-limits/classy-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/classy-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/classy-org/finops/classy-org-finops.yml
  title: ''
  type: FinOps
  url: finops/classy-org-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://pro.gofundme.com/feed/
created: '2026-07-03'
description: Classy is an online fundraising platform for nonprofits - donation forms, peer-to-peer campaigns, crowdfunding, and event/ticketing pages - built around Organizations, Campaigns, Fundraising Pages, Fundraising Teams, Transactions, Recurring Donation Plans, Members, Supporters, and Designations. GoFundMe acquired Classy in 2022 and announced in 2025 that the Classy product and brand are being folded into GoFundMe Pro; the Classy name is being retired through 2026 while the underlying software, the api.classy.org/2.0 REST API, and the developer docs (developers.classy.org, now redirecting to developers.gofundme.com/pro) continue to operate under the GoFundMe Pro banner.
finops:
- has_sources: true
  method: generated
  name: Classy Finops
  primary_unit: ''
  service_category: Nonprofit Fundraising Software
  slug: classy-org-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/classy-org.png
layout: provider
modified: '2026-07-03'
name: Classy
nav: Providers
network: true
overview: 'Classy publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Authentication API, Campaigns API, Designations API, and 7 more. Tagged areas include Non-Profit, Fundraising, Donations, Peer-to-Peer, and Philanthropy.


  The Classy catalog on APIs.io includes 1 Spectral governance ruleset.


  Classy''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Classy Plans Pricing
  plan_count: 4
  slug: classy-org-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 3
  name: Classy Rate Limits
  slug: classy-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Classy API Rules
  rule_count: 54
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 3
  slug: classy-org-rules
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 52.5
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 26.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/classy-org/classy-org-2026-07-25T205526.png
security:
- kind: authentication
  name: Classy Authentication
  slug: classy-org-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Classy Domain Security
  slug: classy-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: classy-org
tags:
- Non-Profit
- Fundraising
- Donations
- Peer-to-Peer
- Philanthropy
- Payments
- GoFundMe Pro
website: https://www.classy.org
---
