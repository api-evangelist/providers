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
- acting_count: 8
  human_in_the_loop: 0
  name: Tithe.ly Agentic Access
  operation_count: 11
  slug: tithely-agentic-access
  summary_line: 11 operations · 8 acting
api_count: 1
apis:
- baseURL: https://tithe.ly/api/v2
  baseurl_source: declared
  description: Authentication and login.
  name: Tithe.ly Accounts API
  slug: tithely-accounts-api
- baseURL: https://tithe.ly/api/v2
  baseurl_source: declared
  description: Send templated transactional email.
  name: Tithe.ly Mail API
  slug: tithely-mail-api
- baseURL: https://tithe.ly/api/v2
  baseurl_source: declared
  description: Look up churches/organizations.
  name: Tithe.ly Organizations API
  slug: tithely-organizations-api
- baseURL: https://tithe.ly/api/v2
  baseurl_source: declared
  description: Giving funds a donation is allocated to.
  name: Tithe.ly Payment Categories API
  slug: tithely-payment-categories-api
- baseURL: https://tithe.ly/api/v2
  baseurl_source: declared
  description: V1 tokenized payment methods and charges.
  name: Tithe.ly Payments API
  slug: tithely-payments-api
- baseURL: https://tithe.ly/api/v2
  baseurl_source: declared
  description: Create donation transactions.
  name: Tithe.ly Transactions API
  slug: tithely-transactions-api
artifact_total: 20
collections:
- collection_type: open
  name: Tithe.ly Accounts API
  slug: open-tithely-accounts-api
- collection_type: open
  name: Tithe.ly Accounts Mail API
  slug: open-tithely-mail-api
- collection_type: open
  name: Tithe.ly Accounts Organizations API
  slug: open-tithely-organizations-api
- collection_type: open
  name: Tithe.ly Accounts Payment Categories API
  slug: open-tithely-payment-categories-api
- collection_type: open
  name: Tithe.ly Accounts Payments API
  slug: open-tithely-payments-api
- collection_type: open
  name: Tithe.ly Accounts Transactions API
  slug: open-tithely-transactions-api
- collection_type: open
  name: Tithe.ly API
  slug: open-tithely
common:
- group: agent
  href: https://artifacts.apis.io/tithely/agentic-access/tithely-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tithely-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/tithely/security/tithely-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tithely-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/tithely/authentication/tithely-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tithely-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tithely
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tithe-ly
- group: company
  title: ''
  type: Website
  url: https://get.tithe.ly/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tithe.ly/reference/introduction
- group: commercial
  href: https://artifacts.apis.io/tithely/plans/tithely-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tithely-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tithely/rate-limits/tithely-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tithely-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tithely/finops/tithely-finops.yml
  title: ''
  type: FinOps
  url: finops/tithely-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://get.tithe.ly/blog/rss.xml
created: '2026-07-03'
description: Tithe.ly is a church technology platform for online and mobile giving, church management (ChMS), branded church apps, websites, events, and messaging. Its developer API lets churches and approved partners create donations, tokenize cards and bank accounts for PCI-safe payments, charge one-time and recurring gifts, manage giving funds (payment categories), and look up organizations. API access is gated - it is granted by request to organizations that use (or are moving to) Tithe.ly, and approved requesters receive public and private API keys by email. There are two documented generations - a V1 payments/tokenization API (Tithely.js plus charge endpoints) and a V2 REST API (organizations, transactions, funds, and mail).
finops:
- has_sources: true
  method: generated
  name: Tithe.ly Finops
  primary_unit: ''
  service_category: Payments and Fundraising
  slug: tithely-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tithely.png
layout: provider
modified: '2026-07-03'
name: Tithe.ly
nav: Providers
network: true
overview: 'Tithe.ly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Accounts API, Mail API, Organizations API, and 3 more. Tagged areas include Church Giving, Donations, Fundraising, Payments, and Non-Profit.


  The Tithe.ly catalog on APIs.io includes 1 Spectral governance ruleset.


  Tithe.ly''s developer surface includes authentication, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Tithe.ly Plans Pricing
  plan_count: 4
  slug: tithely-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 3
  name: Tithe.ly Rate Limits
  slug: tithely-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Tithe.ly API Rules
  rule_count: 65
  severity_counts:
    error: 61
    hint: 0
    info: 2
    warn: 2
  slug: tithely-rules
score:
  band: thin
  composite: 29.1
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
    base: 31.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.14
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
    contract_quality: 54.0
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 29.1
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
screenshot: https://apis.io/screenshots/tithely/tithely-2026-09-02T163821.png
security:
- kind: authentication
  name: Tithe.ly Authentication
  slug: tithely-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Tithe.ly Domain Security
  slug: tithely-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tithely
tags:
- Church Giving
- Donations
- Fundraising
- Payments
- Non-Profit
- ChMS
- Faith
website: https://get.tithe.ly/
---
