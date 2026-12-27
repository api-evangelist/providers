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
  href: https://artifacts.apis.io/deduce-ai/security/deduce-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deduce-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.deduce.com
- group: other
  title: ''
  type: Product
  url: https://www.deduce.com/product/
- group: other
  title: ''
  type: UseCases
  url: https://www.deduce.com/use-cases/
- group: other
  title: ''
  type: NewAccountFraud
  url: https://www.deduce.com/use-cases/new-account-fraud/
- group: other
  title: ''
  type: CheckoutFraud
  url: https://www.deduce.com/use-cases/checkout-fraud/
- group: company
  title: ''
  type: Partners
  url: https://www.deduce.com/partners/
- group: other
  title: ''
  type: Resources
  url: https://www.deduce.com/resources/
- group: company
  title: ''
  type: Blog
  url: https://www.deduce.com/blog/
- group: other
  title: ''
  type: Company
  url: https://www.deduce.com/company/
- group: operate
  title: ''
  type: Contact
  url: https://www.deduce.com/contact-us/
- group: start
  title: ''
  type: DocumentationPortal
  url: https://docs.deduce.com
- group: start
  title: ''
  type: Signup
  url: https://docs.deduce.com/signup
- group: start
  title: ''
  type: Login
  url: https://docs.deduce.com/signin
- group: build
  title: ''
  type: GitHub
  url: https://github.com/deduce-com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deduce
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/deduceinc
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.deduce.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.deduce.com/terms-and-conditions/
- group: commercial
  href: https://artifacts.apis.io/deduce-ai/terms/deduce-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deduce-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deduce-ai/eligibility/deduce-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deduce-ai-eligibility.yml
created: '2026-05-25'
description: Deduce is a New York City-based identity intelligence and fraud-prevention company focused on detecting stolen and synthetic identities, including the rapidly growing class of AI-generated identities used to bypass traditional Know Your Customer and onboarding controls. The company operates the Deduce Identity Graph, an activity-backed U.S. identity network the firm describes as covering 185 million weekly active users and 1.5 billion daily events, used to deliver real-time multi-contextual risk and fraud signals during new account opening, login, and checkout. Deduce sells a real-time API-based fraud-risk scoring product, a Multicontextual Identity Insights service, and a browser-based dashboard for traffic segmentation, anomaly detection, and forensic review, with pre-built integrations into common identity platforms (Auth0, Microsoft Entra External ID / Azure AD B2C, ForgeRock / Ping, Gluu) alongside a native REST API. The company sells to banks, fintechs, lenders, BNPL providers,
  retail, travel, and payments platforms; its commercial model is enterprise contracts, and its developer documentation, OpenAPI definitions, and integration guides sit behind an authenticated portal, with no public GitHub repositories, no public SDKs, and no published machine-readable API specification.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deduce-ai.png
layout: provider
modified: '2026-05-25'
name: Deduce
nav: Providers
network: true
overview: 'Deduce is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Identity, Fraud Prevention, Risk Scoring, Synthetic Identity, and Account Takeover.


  Deduce''s developer surface includes engineering blog, signup flow, GitHub presence, and 18 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.83
      facet: regulatory
      mean: 19.5
      score: 7.3
      weight: 0.15
    base: 12.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deduce-ai/deduce-ai-2026-06-20T175759.png
security:
- kind: domain-security
  name: Deduce Domain Security
  slug: deduce-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: deduce-ai
tags:
- Identity
- Fraud Prevention
- Risk Scoring
- Synthetic Identity
- Account Takeover
- New Account Fraud
- Checkout Fraud
- Identity Graph
- Artificial Intelligence
- GenAI Fraud
- KYC
- Onboarding
- Banking
- Fintech
- Payments
website: https://www.deduce.com
---
