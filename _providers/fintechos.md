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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fintechos/security/fintechos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintechos-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fintechos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fintechos.com/Home.htm
- group: start
  title: ''
  type: DeveloperPortal
  url: https://community.fintechos.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://academy.fintechos.com/learn
- group: company
  title: ''
  type: Blog
  url: https://fintechos.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fintechos.com/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fintechos.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/fintechos/security/fintechos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fintechos-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fintechos/terms/fintechos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fintechos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fintechos/privacy/fintechos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fintechos-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/fintechos/ai-preferences/fintechos-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fintechos-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fintechos/data-license/fintechos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fintechos-data-license.yml
created: '2026-07-17'
description: FintechOS is an AI-powered financial product operations platform that enables banks, lenders, and insurers to configure, price, launch, and manage financial products with reduced dependency on legacy core systems. The platform combines unified product operations, agentic workflow orchestration, and governed AI to streamline origination, servicing, underwriting, and compliance across banking and insurance. It exposes a low-code development environment with Server SDK and Client SDK layers and REST APIs, documented at docs.fintechos.com, with a gated developer community and an academy for onboarding. Founded in Romania with headquarters in the United Kingdom, FintechOS is a portfolio company of Earlybird and was added to the API Evangelist network for enrichment.
image: https://fintechos.com/wp-content/uploads/2026/04/Section-1.png
layout: provider
modified: '2026-07-19'
name: FintechOS
nav: Providers
network: true
overview: 'FintechOS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Insurance, and Lending.


  FintechOS''s developer surface includes documentation, getting-started guide, engineering blog, and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.13
      facet: regulatory
      mean: 16.6
      score: 9.1
      weight: 0.15
    base: 17.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.18
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 32.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.2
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
screenshot: https://apis.io/screenshots/fintechos/fintechos-2026-07-25T214549.png
security:
- kind: domain-security
  name: FintechOS Domain Security
  slug: fintechos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fintechos
tags:
- Company
- Fintech
- Banking
- Insurance
- Lending
- Low-Code
- Financial Services
- Digital Transformation
- Product Operations
- Artificial Intelligence
website: https://fintechos.com/
---
