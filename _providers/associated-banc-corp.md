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
api_count: 1
apis:
- description: Associated Bank surfaces core-banking integration through its core provider, Jack Henry, via the jXchange SOAP API platform. Documented services for this institution include Account History Search, Ac
  name: Associated Bank jXchange (Jack Henry) Integration
  slug: associated-bank-jxchange
artifact_total: 2
common:
- group: operate
  title: ''
  type: ChangeLog
  url: https://newsroom.associatedbank.com/releases
- group: auth
  href: https://artifacts.apis.io/associated-banc-corp/security/associated-banc-corp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/associated-banc-corp-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/associated-banc-corp/llms/associated-banc-corp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/associated-banc-corp-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.associatedbank.com/
- group: company
  title: ''
  type: Blog
  url: https://newsroom.associatedbank.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/associated-bank
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.associatedbank.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.associatedbank.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.associatedbank.com/contact
- group: commercial
  href: https://artifacts.apis.io/associated-banc-corp/terms/associated-banc-corp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/associated-banc-corp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/associated-banc-corp/privacy/associated-banc-corp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/associated-banc-corp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/associated-banc-corp/eligibility/associated-banc-corp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/associated-banc-corp-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/associated-banc-corp/data-license/associated-banc-corp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/associated-banc-corp-data-license.yml
created: '2026-07-23'
description: Associated Bank, N.A. is the primary banking subsidiary of Associated Banc-Corp (NYSE ASB), a nationally chartered commercial bank and the largest bank holding company headquartered in Wisconsin, based in Green Bay. With roughly $50 billion in total assets following the April 2026 acquisition of American National Corporation, Associated operates a full-service Midwest banking franchise of more than 200 locations across Wisconsin, Illinois, Iowa, Minnesota, Missouri and Nebraska, offering consumer, business, commercial and wealth-management services. Associated does not publish a first-party public developer portal or downloadable OpenAPI/Swagger specifications. Its digital banking runs on a core-provider stack (Jack Henry), and consumer-permissioned data access is delivered through third-party aggregators (Plaid, Tink/TrueLayer) rather than a direct first-party API. Its commercial treasury customers use the login-gated Associated Connect platform. No FDX participation or CFPB
  Section 1033 data-access posture is publicly documented as of this review.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-24'
name: Associated Bank
nav: Providers
network: true
overview: 'Associated Bank is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, United States, Regional Bank, and Commercial Banking.


  Associated Bank''s developer surface includes changelog, engineering blog, support, and 10 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.2
      facet: regulatory
      mean: 20.4
      score: 5.7
      weight: 0.15
    base: 15.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.6
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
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
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/associated-banc-corp/associated-banc-corp-2026-07-25T201444.png
security:
- kind: domain-security
  name: Associated Bank Domain Security
  slug: associated-banc-corp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: associated-banc-corp
tags:
- Financial Services
- Banking
- United States
- Regional Bank
- Commercial Banking
- Open Finance
website: https://www.associatedbank.com/
---
