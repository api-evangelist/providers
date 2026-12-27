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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cibc/security/cibc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cibc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/cibc/llms/cibc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cibc-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.cibc.com
- group: company
  title: ''
  type: About
  url: https://www.cibc.com/en/about-cibc.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cibc
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cibc
- group: docs
  title: ''
  type: Documentation
  url: https://www.cibc.com/en/commercial/business-solutions/managing-cash-flow/cash-management-services.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cibc.com/en/privacy-security/privacy-policy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cibc.com/en/legal.html
- group: other
  title: ''
  type: DataAggregator
  url: https://plaid.com/institutions/cibc/
- group: company
  title: ''
  type: Website
  url: https://us.cibc.com
- group: other
  href: https://artifacts.apis.io/cibc/privacy/cibc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cibc-privacy-policy.yml
created: '2026-07-23'
description: 'Canadian Imperial Bank of Commerce (CIBC) is a Schedule I domestic chartered bank and one of Canada''s Big Six, formed in 1961 through the merger of the Canadian Bank of Commerce and the Imperial Bank of Canada and headquartered in Toronto, Ontario. Serving roughly eleven million personal, business, commercial, wealth, and capital-markets clients across Personal & Business Banking, Wealth Management, and Capital Markets, CIBC is a participant in the shared Canadian rails, including Interac e-Transfer and Payments Canada settlement systems. Canada has no operational open-banking mandate today: the federal Consumer-Driven Banking framework legislated in Budget 2024 and the 2024 Fall Economic Statement, overseen by the Financial Consumer Agency of Canada (FCAC), is not yet live, so access remains voluntary and fragmented. CIBC runs no first-party public developer portal (developer.cibc.com does not resolve) and publishes no downloadable OpenAPI or Swagger specifications. Consumer-permissioned
  data access is aggregator-mediated: CIBC signed a tokenized data-access agreement with U.S. aggregator MX (announced August 2022, MX''s first in Canada) to let clients share financial data with third-party apps without exposing banking credentials, and its accounts are also reachable through Plaid (Assets, Auth, Balance). Corporate connectivity is offered through CIBC SWIFT Corporate Access (SCA) file exchange rather than a public REST API, so CIBC''s honest public API surface today is aggregator-mediated only, pending the coming Consumer-Driven Banking regime.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: CIBC
nav: Providers
network: true
overview: 'CIBC is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Big Six, and Schedule I Bank.


  CIBC''s developer surface includes documentation and 11 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 20.4
      score: 9.6
      weight: 0.15
    base: 12.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.66
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cibc/cibc-2026-07-25T205336.png
security:
- kind: domain-security
  name: CIBC Domain Security
  slug: cibc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cibc
tags:
- Financial Services
- Banking
- Canada
- Big Six
- Schedule I Bank
- Open Finance
- Consumer-Driven Banking
- Interac
- Payments
website: https://www.cibc.com
---
