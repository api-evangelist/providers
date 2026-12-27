---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: WeLab Bank's Open API programme, published under the Hong Kong Monetary Authority Open API Framework and linked as "Open API" from the welab.bank site footer. The developer portal at portal-sandbox.we
  name: WeLab Bank Open API
  slug: welab-bank-open-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/welab/security/welab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/welab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.welab.co/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal-sandbox.welab.bank/
- group: operate
  title: ''
  type: Support
  url: https://www.welab.bank/en/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.welab.bank/en/support/faq/
- group: company
  title: ''
  type: Blog
  url: https://www.welab.bank/en/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.welab.bank/en/newsroom/
- group: company
  title: ''
  type: About
  url: https://www.welab.bank/en/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.welab.bank/en/legal/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.welab.bank/en/legal/privacy-policy/
- group: auth
  title: ''
  type: RegulatoryDisclosures
  url: https://www.welab.bank/en/legal/regulatory-disclosures/
- group: auth
  title: ''
  type: SecurityTips
  url: https://www.welab.bank/en/legal/security-tips/
- group: company
  title: ''
  type: Careers
  url: https://www.welab.co/en/careers/
- group: auth
  href: https://artifacts.apis.io/welab/authentication/welab-authentication.yml
  title: ''
  type: Authentication
  url: authentication/welab-authentication.yml
- group: design
  href: https://artifacts.apis.io/welab/conformance/welab-conformance.yml
  title: ''
  type: Conformance
  url: conformance/welab-conformance.yml
- group: design
  href: https://artifacts.apis.io/welab/lifecycle/welab-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/welab-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/welab/llms/welab-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/welab-llms.txt
- group: other
  title: ''
  type: SecondaryMarketListing
  url: https://www.hiive.com/securities/welab-stock
- group: commercial
  href: https://artifacts.apis.io/welab/terms/welab-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/welab-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/welab/privacy/welab-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/welab-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/welab/eligibility/welab-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/welab-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/welab/data-license/welab-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/welab-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: WeLab Bank's own footer "Open API" link goes to portal-sandbox.welab.bank, a registered-third-party-service-provider portal that answers every non-interactive client with a Cloudflare 403, and its sandbox gateway api-sandbox.welab.bank refuses anonymous requests at the TLS layer with HTTP 400 "No required SSL certificate was sent" — so the account balance/status/transaction contract cannot be read without a WeLab-issued client certificate.
  evidence:
  - status: 400
    url: https://api-sandbox.welab.bank/
  - status: 403
    url: https://portal-sandbox.welab.bank/
  - status: 200
    url: https://www.welab.bank/en/legal/maintenance-schedule/
  reason: partner-login
  state: gated
created: '2026-08-05'
description: 'WeLab is a Hong Kong-headquartered fintech group founded in 2013 (incorporated November 2012 as WeLend) by Simon Loong, Kelly Wong and Frances Kang, operating consumer lending, digital banking and payments businesses across Hong Kong, mainland China and Indonesia. Its brands include WeLend (Hong Kong online lending), WeLab Digital and Taoxinji (mainland China), WeLab Pay, Tianmian Lab, and two licensed digital banks — WeLab Bank Limited, one of Hong Kong''s virtual banks licensed by the Hong Kong Monetary Authority in April 2019 and launched to the public in July 2020, and Bank Saqu (formerly Bank Jasa Jakarta) in Indonesia. WeLab Bank is the group''s API-bearing entity: under the HKMA Open API Framework it publishes an "Open API" developer portal for registered third-party service providers, backed by dedicated production and sandbox API gateways that require a client certificate (mutual TLS) before any request is served. Investors across its funding rounds include Sequoia
  Capital, Alibaba Entrepreneurs Fund, Credit Suisse and Allianz.'
image: https://www.welab.bank/uploads/We_Lab_Bank_logo_en_b54140e004.png
layout: provider
modified: '2026-08-05'
name: WeLab
nav: Providers
network: true
overview: 'WeLab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Digital Banking, Virtual Bank, Open Banking, and Hong Kong.


  WeLab''s developer surface includes support, engineering blog, authentication, and 19 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 20.4
      score: 16.1
      weight: 0.15
    base: 20.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.87
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
    - southeast-asia
  previous_composite: 19.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/welab/welab-2026-09-02T170601.png
security:
- kind: authentication
  name: WeLab Authentication
  slug: welab-authentication
  summary_line: mutualTLS · 1 scheme
- kind: domain-security
  name: WeLab Domain Security
  slug: welab-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: welab
tags:
- Fintech
- Digital Banking
- Virtual Bank
- Open Banking
- Hong Kong
- Indonesia
- Consumer Lending
- Payments
- Hkma Open API
- Financial Services
website: https://www.welab.co/
---
