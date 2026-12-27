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
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.lentra.ai/
- group: company
  title: ''
  type: About
  url: https://lentra.ai/about-us
- group: company
  title: ''
  type: Blog
  url: https://blog.lentra.ai/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.lentra.ai/rss/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lentra.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lentra.ai/terms-and-conditions
- group: company
  title: ''
  type: Careers
  url: https://lentra.ai/careers
- group: auth
  href: https://artifacts.apis.io/lentra/security/lentra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lentra-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.lentra.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lentra/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/lentra
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCUnrvCyvzQKYBGKCFbSAA1g
- group: build
  href: https://artifacts.apis.io/lentra/packages/lentra-packages.yml
  title: ''
  type: Packages
  url: packages/lentra-packages.yml
- group: design
  href: https://artifacts.apis.io/lentra/components/lentra-components.yml
  title: ''
  type: Components
  url: components/lentra-components.yml
- group: design
  href: https://artifacts.apis.io/lentra/conformance/lentra-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lentra-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lentra/security/lentra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lentra-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lentra/well-known/lentra-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lentra-well-known.yml
- group: agent
  href: https://artifacts.apis.io/lentra/llms/lentra-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lentra-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lentra/terms/lentra-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lentra-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lentra/compliance/lentra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lentra-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/lentra/data-license/lentra-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lentra-data-license.yml
created: '2026-07-17'
description: Lentra is a Pune, India based cloud-native digital lending platform for banks and non-banking financial companies. Built on a microservices architecture with customisable customer journeys, the platform spans loan origination (GoNoGo), loan management (1LMS), data and machine learning operations (Lentra MLOps), and data transfer (TransferX), alongside standalone modules for MultiBureau credit bureau access, identity and video KYC verification, collateral management, document management, co-lending and bank reconciliation. Lentra packages these into pre-built retail, business and agriculture lending journeys - home, personal, education, vehicle, consumer durable and credit card loans, equipment finance, working capital, supply chain finance and agri/KCC lending - delivered SaaS on a per-user or per-transaction basis to institutions including HDFC Bank, State Bank of India, IDFC and TVS Credit. The company is an Open Credit Enablement Network (OCEN) participant and maintains a
  public trust center covering SOC 2 Type II, SOC 3, ISO 27001:2022, ISO 27017, ISO 27018, ISO 27701, ISO 22301:2019 and CSA STAR. Lentra sells to enterprises directly; it does not operate a public self-service developer portal or publish an open API reference.
image: https://lentra.ai/img/logo/logo-new.svg
layout: provider
modified: '2026-07-19'
name: Lentra
nav: Providers
network: true
overview: 'Lentra is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Lending, Loan Origination, and Banking.


  Lentra''s developer surface includes engineering blog, YouTube channel, and 19 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.05
      facet: regulatory
      mean: 20.4
      score: 13.4
      weight: 0.15
    base: 14.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 13.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lentra/lentra-2026-07-25T224920.png
security:
- kind: domain-security
  name: Lentra Domain Security
  slug: lentra-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Lentra Trust Center
  slug: lentra-trust-center
  summary_line: SOC 2 Type II, SOC 3, ISO/IEC 27001, ISO/IEC 27001:2022, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27701, ISO 22301:2019, CSA STAR
slug: lentra
tags:
- Company
- Fintech
- Lending
- Loan Origination
- Banking
- Credit
- Software-as-a-Service
- India
- Financial Services
website: https://www.lentra.ai/
---
