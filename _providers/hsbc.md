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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The HSBC Developer Portal exposes a catalogue of APIs covering Open Banking (UK/EU PSD2 Account Information, Payment Initiation, Confirmation of Funds), global payments solutions, and corporate bankin
  name: HSBC Developer Portal APIs
  slug: hsbc-developer-portal
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hsbc/security/hsbc-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/hsbc-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/hsbc/well-known/hsbc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hsbc-well-known.yml
- group: other
  href: https://artifacts.apis.io/hsbc/hosts/hsbc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/hsbc-hosts.yml
- group: build
  href: https://artifacts.apis.io/hsbc/integrations/hsbc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/hsbc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hsbc/vendors/hsbc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/hsbc-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.hsbc.com/news-and-views/news
- group: company
  title: ''
  type: Blog
  url: https://www.hsbc.com/news-and-views/news
- group: auth
  href: https://artifacts.apis.io/hsbc/security/hsbc-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hsbc-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hsbc/security/hsbc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hsbc-domain-security.yml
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
  type: Website
  url: https://www.hsbc.com/
- group: start
  title: ''
  type: Portal
  url: https://develop.hsbc.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.hsbc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.hsbc.com/web-hub/apis
- group: docs
  title: ''
  type: APIReference
  url: https://developer.hsbc.com/web-hub/apis
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.hsbc.com/web-hub/register
- group: operate
  title: ''
  type: Support
  url: https://developer.hsbc.com/web-hub/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.hsbc.com/web-hub/termsConditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.hsbc.com/web-hub/privacyNotice
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/hsbc/workspace/hsbc-api
coverage:
  checked: '2026-12-23'
  detail: Developer portal renders docs via JavaScript with no publicly accessible OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://developer.hsbc.com/web-hub/apis
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-05'
description: One of the world's largest banking and financial services organizations headquartered in London. Serves over 40 million customers globally with a strong presence in Asia, Europe, and the Americas. Operates a public Developer Portal (develop.hsbc.com) exposing Open Banking, payments, accounts, and global payments solutions APIs for partners and third-party providers.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hsbc.png
layout: provider
modified: '2026-10-06'
name: HSBC
nav: Providers
network: true
overview: 'HSBC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Banks, Global Banking, Open Banking, and PSD2.


  HSBC''s developer surface includes engineering blog, developer portal, documentation, API reference, getting-started guide, support, and 15 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 20.4
      score: 22.3
      weight: 0.15
    base: 20.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.19
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.6
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 58.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hsbc/hsbc-2026-06-20T182858.png
security:
- kind: domain-security
  name: HSBC Domain Security
  slug: hsbc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: HSBC Vulnerability Disclosure
  slug: hsbc-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: hsbc
tags:
- Finance
- Banks
- Global Banking
- Open Banking
- PSD2
website: https://www.hsbc.com/
---
