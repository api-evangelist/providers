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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/withcoverage/security/withcoverage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withcoverage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withcoverage.com
- group: start
  title: ''
  type: Login
  url: https://app.withcoverage.com/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.withcoverage.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.withcoverage.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/withcoverage/terms/withcoverage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/withcoverage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/withcoverage/privacy/withcoverage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/withcoverage-privacy-policy.yml
- group: docs
  href: https://artifacts.apis.io/withcoverage/ai-preferences/withcoverage-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/withcoverage-ai-preferences.yml
created: '2026-07-17'
description: WithCoverage is a technology-driven risk management and commercial insurance platform that aims to replace the traditional insurance broker for growing businesses. It pairs a team of insurance advisors, claims specialists, and attorneys with an AI-powered digital platform to analyze policies, reduce premiums, manage certificates of insurance, and handle claims proactively as companies scale. Headquartered in New York City and backed by venture investors including 8vc, WithCoverage operates in the insurtech sector. This API Evangelist profile was created as a portfolio lead and enriched by the pipeline; the company currently exposes no public developer API surface (client access is through the app.withcoverage.com web application).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/withcoverage.png
layout: provider
modified: '2026-07-21'
name: Withcoverage
nav: Providers
network: true
overview: Withcoverage is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Insurtech, Insurance, Risk Management, and Commercial Insurance.
random_paper: 8
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 13.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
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
  previous_composite: 12.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/withcoverage/withcoverage-2026-09-02T170846.png
security:
- kind: domain-security
  name: Withcoverage Domain Security
  slug: withcoverage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: withcoverage
tags:
- Company
- Insurtech
- Insurance
- Risk Management
- Commercial Insurance
- Brokerage
- Claims
- Fintech
website: https://withcoverage.com
---
