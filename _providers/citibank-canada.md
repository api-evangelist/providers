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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Citigroup's group-level institutional API platform (Citi Developer Experience / CitiConnect, from Treasury and Trade Solutions) that Citi Canada's corporate and institutional clients integrate with fo
  name: Citi Institutional (CitiConnect) API Platform
  slug: citi-institutional-citiconnect-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/citibank-canada/security/citibank-canada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citibank-canada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.citigroup.com/citi/about/countries-and-jurisdictions/canada.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.citi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.citi.com/apis/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Citi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/citi
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.citigroup.com/global/privacy
- group: agent
  href: https://artifacts.apis.io/citibank-canada/llms/citibank-canada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citibank-canada-llms.txt
created: '2026-07-23'
description: Citibank Canada (Citi Canada) is the Canadian arm of Citigroup, chartered under Canada's Bank Act as a Schedule II (foreign bank subsidiary) deposit-taking institution, established in 1919 in Toronto and headquartered at Citigroup Place, 123 Front Street West. It is a member of the Canadian Bankers Association and the Canada Deposit Insurance Corporation (CDIC). Citi Canada is an institutional and corporate bank only — securities trading, cash management, treasury, trade finance, custody, clearing, securities financing and private banking — having exited Canadian consumer retail banking years ago (its MasterCard portfolio was sold to CIBC in 2010 and CitiFinancial Canada, now Fairstone, was divested in 2017). It runs no Canada-specific developer portal; its corporate and institutional clients integrate through Citigroup's group-level Citi Developer Experience and CitiConnect API platform for payments, statements/reporting, balance inquiry and FX. Canada has no operational open-banking
  mandate — the federal Consumer-Driven Banking framework (Budget 2024 / FES 2024, overseen by the FCAC) is legislated but not yet live — and because Citi Canada holds no retail consumer accounts here, consumer data-aggregation access is not applicable to this entity.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Citibank Canada
nav: Providers
network: true
overview: 'Citibank Canada is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Schedule II Bank, and Institutional Banking.


  Citibank Canada''s developer surface includes documentation and 7 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.59
      facet: regulatory
      mean: 20.4
      score: 3.1
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.96
  coverage:
    artifact_dirs: 5
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 19.0
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 3.1
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/citibank-canada/citibank-canada-2026-07-25T205424.png
security:
- kind: domain-security
  name: Citibank Canada Domain Security
  slug: citibank-canada-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: citibank-canada
tags:
- Financial Services
- Banking
- Canada
- Schedule II Bank
- Institutional Banking
- Treasury and Trade
- Corporate Banking
- Payments
website: https://www.citigroup.com/citi/about/countries-and-jurisdictions/canada.html
---
