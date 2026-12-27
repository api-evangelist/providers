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
  url: https://theretailequation.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theretailequation.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theretailequation.com/terms/
- group: operate
  title: ''
  type: Support
  url: mailto:consumerinquiry@theretailequation.com
- group: auth
  href: https://artifacts.apis.io/theretailequation/security/theretailequation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theretailequation-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/theretailequation/terms/theretailequation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/theretailequation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/theretailequation/privacy/theretailequation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/theretailequation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/theretailequation/eligibility/theretailequation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/theretailequation-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/theretailequation/ai-preferences/theretailequation-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/theretailequation-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/theretailequation/data-license/theretailequation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/theretailequation-data-license.yml
created: '2026-07-17'
description: The Retail Equation (TRE) is an Irvine, California software and analytics company that helps retailers detect and prevent fraudulent transactions and reduce return/exchange policy abuse. Its core Transaction Authorization service analyzes a shopper's linked purchase, return, and exchange history in real time and returns an approve, warn, or deny recommendation at the point of return — scoring transaction frequency, value, and receipt status while explicitly excluding demographic factors. TRE is part of Appriss Retail. The public web presence is a marketing and consumer-inquiry site plus an authenticated retailer Return Activity Report (RAR) portal; no public developer program, API documentation, SDKs, or OpenAPI surface is published.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/theretailequation.png
layout: provider
modified: '2026-07-21'
name: Theretailequation
nav: Providers
network: true
overview: 'Theretailequation is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Returns, Fraud Prevention, and Transaction Authorization.


  Theretailequation''s developer surface includes support and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.32
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/theretailequation/theretailequation-2026-09-02T163510.png
security:
- kind: domain-security
  name: Theretailequation Domain Security
  slug: theretailequation-domain-security
  summary_line: TLSv1.3 · DMARC
slug: theretailequation
tags:
- Company
- Retail
- Returns
- Fraud Prevention
- Transaction Authorization
- Analytics
- Loss Prevention
website: https://theretailequation.com
---
