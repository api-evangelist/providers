---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: HSBC group corporate transaction-banking API for initiating outbound payments programmatically, documented on HSBC's Developer Portal and available to wholesale clients including HSBC USA corporate re
  name: Treasury - Payment Initiation
  slug: treasury-payment-initiation
- description: HSBC group corporate collections API consolidating multiple collection and receivables channels behind a single interface, documented on HSBC's Developer Portal for wholesale clients. API reference an
  name: Omni Collect - Single API
  slug: omni-collect
artifact_total: 4
common:
- group: company
  title: ''
  type: Blog
  url: https://www.us.hsbc.com/investments/insights/
- group: start
  title: ''
  type: Signup
  url: https://www.us.hsbc.com/register/
- group: company
  title: ''
  type: Website
  url: https://www.us.hsbc.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hsbc.com
- group: docs
  title: ''
  type: Documentation
  url: https://develop.hsbc.com/apis
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hsbc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hsbc
- group: company
  title: ''
  type: About
  url: https://www.about.us.hsbc.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.us.hsbc.com/privacy-notice/
- group: operate
  title: ''
  type: Support
  url: https://www.us.hsbc.com/customer-service/
- group: operate
  title: ''
  type: Contact
  url: https://develop.hsbc.com/contact-us
- group: agent
  href: https://artifacts.apis.io/hsbc-usa/well-known/hsbc-usa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hsbc-usa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/hsbc-usa/well-known/hsbc-usa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hsbc-usa-security.txt
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/hsbc-vdp-pro
- group: auth
  href: https://artifacts.apis.io/hsbc-usa/security/hsbc-usa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hsbc-usa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hsbc-usa/security/hsbc-usa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hsbc-usa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hsbc-usa/llms/hsbc-usa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hsbc-usa-llms.txt
- group: other
  href: https://artifacts.apis.io/hsbc-usa/privacy/hsbc-usa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hsbc-usa-privacy-policy.yml
created: '2026-07-23'
description: HSBC USA is the United States arm of HSBC Holdings plc, operating principally through HSBC Bank USA, N.A., a nationally chartered bank supervised by the Office of the Comptroller of the Currency (OCC). After exiting mass-market domestic retail banking in 2022 — selling its East Coast branches and national online deposit business to Citizens and its West Coast branches to Cathay Bank — HSBC refocused its US operations on global wholesale, commercial and corporate banking, global banking and markets, and wealth management for internationally connected clients. On the open-finance front, HSBC USA does not publish a US-specific first-party developer program; public API access is provided through HSBC's group-wide corporate and institutional Developer Portal (developer.hsbc.com), whose transaction-banking API products serve US wholesale clients but require registration and login to reach the actual API reference and specifications. There is no publicly downloadable OpenAPI, and consumer-permissioned
  data access for remaining US accounts is mediated through third-party aggregators rather than a documented first-party consumer data-sharing API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: HSBC USA
nav: Providers
network: true
overview: 'HSBC USA is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Corporate Banking, and Transaction Banking.


  HSBC USA''s developer surface includes engineering blog, signup flow, documentation, support, and 14 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 20.4
      score: 14.7
      weight: 0.15
    base: 16.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.37
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hsbc-usa/hsbc-usa-2026-07-25T221547.png
security:
- kind: domain-security
  name: HSBC USA Domain Security
  slug: hsbc-usa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HSBC USA Vulnerability Disclosure
  slug: hsbc-usa-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: hsbc-usa
tags:
- Financial Services
- Banking
- United States
- Corporate Banking
- Transaction Banking
- Wealth Management
- Open Finance
- Payments
website: https://www.us.hsbc.com/
---
