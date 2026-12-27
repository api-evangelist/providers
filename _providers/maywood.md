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
  href: https://artifacts.apis.io/maywood/security/maywood-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maywood-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/maywood/llms/maywood-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maywood-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.maywoodai.com/
- group: company
  title: ''
  type: Blog
  url: https://www.maywoodai.com/news
- group: start
  title: ''
  type: SignUp
  url: https://www.maywoodai.com/signup
- group: start
  title: ''
  type: Login
  url: https://investment-bank.maywoodai.com/signin
- group: operate
  title: ''
  type: Support
  url: https://www.maywoodai.com/request-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.maywoodai.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.maywoodai.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.maywoodai.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maywood/
- group: commercial
  href: https://artifacts.apis.io/maywood/terms/maywood-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maywood-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maywood/privacy/maywood-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maywood-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maywood/compliance/maywood-compliance.yml
  title: ''
  type: Attestations
  url: compliance/maywood-compliance.yml
- group: other
  href: https://artifacts.apis.io/maywood/eligibility/maywood-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maywood-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maywood/ai-preferences/maywood-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maywood-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maywood/data-license/maywood-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maywood-data-license.yml
created: '2026-07-17'
description: 'Maywood is a Y Combinator (W26) artificial-intelligence startup building a finance-compliant, proactive AI platform that automates deal execution for investment banks. The product runs continuously across a banker''s network, pipeline, and active M&A processes, generating client-ready CIMs, pitch decks, and financial models, drafting outreach in the banker''s voice, and managing due-diligence workflows through a connected data layer that updates automatically. Maywood is built to FINRA and SEC requirements: autonomous within scope, human-approved at every external boundary, and fully reconstructable in between. Founded in 2026 and based in New York City, it is an early-stage SaaS company with no public developer API at this time; this profile tracks its public web, security, and trust surfaces so the network can detect an API program when one appears.'
image: https://www.maywoodai.com/assets/logo/maywood-logo-dark.svg
layout: provider
modified: '2026-07-20'
name: Maywood
nav: Providers
network: true
overview: 'Maywood is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Investment Banking, Financial Services, and Fintech.


  Maywood''s developer surface includes engineering blog, signup flow, support, and 14 more developer resources.'
random_paper: 8
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.28
      facet: regulatory
      mean: 20.4
      score: 5.2
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.36
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 5.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/maywood/maywood-2026-10-11T190914.png
security:
- kind: domain-security
  name: Maywood Domain Security
  slug: maywood-domain-security
  summary_line: TLSv1.3 · DMARC
slug: maywood
tags:
- Company
- Artificial Intelligence
- Investment Banking
- Financial Services
- Fintech
- Mergers and Acquisitions
- Deal Execution
- Compliance
- Software-as-a-Service
- Y Combinator
website: https://www.maywoodai.com/
---
