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
- group: company
  title: ''
  type: Website
  url: https://www.theoremlp.com/
- group: company
  title: ''
  type: About
  url: https://www.theoremlp.com/about-us
- group: company
  title: ''
  type: Partnerships
  url: https://www.theoremlp.com/partnerships
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theoremlp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theoremlp.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/theorem-lp/
- group: auth
  href: https://artifacts.apis.io/theorem/security/theorem-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theorem-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/theorem/llms/theorem-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theorem-llms.txt
- group: commercial
  href: https://artifacts.apis.io/theorem/terms/theorem-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/theorem-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/theorem/privacy/theorem-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/theorem-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/theorem/eligibility/theorem-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/theorem-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/theorem/data-license/theorem-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/theorem-data-license.yml
created: '2026-07-17'
description: Theorem builds machine-learning-powered credit underwriting infrastructure for consumer debt markets. Since 2014 the company has priced and purchased billions of dollars in loan volume, powering one of the longest-running investment programs in the market. Its products deliver instant, API-driven credit assessments to lending originators (Custom Loan Integration Programs, or CLIP), score default risk down to individual loan cashflows (Theorem Loan Score, or TLS), and package loans into credit products for capital-market investors (Securitization as a Service). The API is a private, partner-onboarded B2B integration arranged through the partnerships team; there is no public developer portal, published OpenAPI specification, or self-service sign-up. Theorem is backed by Initialized Capital and operates from Silicon Valley, New York City, and Dallas.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/theorem.png
layout: provider
modified: '2026-07-21'
name: Theorem
nav: Providers
network: true
overview: Theorem is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Credit Underwriting, Machine Learning, and Consumer Lending.
random_paper: 36
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 16.6
      score: 9.1
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.38
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/theorem/theorem-2026-09-02T163501.png
security:
- kind: domain-security
  name: Theorem Domain Security
  slug: theorem-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theorem
tags:
- Company
- Fintech
- Credit Underwriting
- Machine Learning
- Consumer Lending
- Loan Securitization
- Capital Markets
- Risk Scoring
- Credit Markets
website: https://www.theoremlp.com/
---
