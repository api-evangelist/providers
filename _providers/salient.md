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
  href: https://artifacts.apis.io/salient/security/salient-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/salient-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trysalient.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://onboarding.trysalient.com/setup-documentation/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://onboarding.trysalient.com/setup-documentation/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.trysalient.com/ai-agent/campaigns
- group: operate
  title: ''
  type: Support
  url: https://trysalient.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trysalient.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trysalient.com/terms
- group: commercial
  href: https://artifacts.apis.io/salient/terms/salient-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/salient-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/salient/privacy/salient-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/salient-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/salient/eligibility/salient-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/salient-eligibility.yml
created: '2026-07-17'
description: Salient (Skwid Inc.) is an AI-native loan servicing and collections platform for consumer lenders — banks, credit unions, captive lenders, and specialty finance companies. It builds compliance-first AI voice and chat agents that automate servicing, collections, audit, insurance claims, chargebacks, and chargeoff workflows with native FDCPA, TCPA, and CFPB compliance. Its named agent products include Taylor (omnichannel servicing and collections), Marshall (automated audit), Flyn (total-loss insurance claims), Alex (chargebacks and disputes), and Melanie (chargeoffs). Founded in 2023 and backed by Andreessen Horowitz, Matrix Partners, and Y Combinator, Salient exposes a partner integration and onboarding API behind an authenticated developer portal. This profile was enriched from public web surfaces; the API reference is gated behind login so no public machine-readable specification was harvested.
image: https://trysalient.com/icon.svg
layout: provider
modified: '2026-07-21'
name: Salient
nav: Providers
network: true
overview: 'Salient is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Lending, Loan Servicing, and Collection.


  Salient''s developer surface includes documentation, support, and 9 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 15.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.52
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
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 14.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/salient/salient-2026-09-02T154329.png
security:
- kind: domain-security
  name: Salient Domain Security
  slug: salient-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: salient
tags:
- Company
- Artificial Intelligence
- Lending
- Loan Servicing
- Collection
- Financial Services
- Fintech
- AI Agents
- Compliance
- Voice
- Debt Collection
website: https://trysalient.com
---
