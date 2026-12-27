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
  url: https://www.modakmakers.com/
- group: operate
  title: ''
  type: Support
  url: https://www.modakmakers.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.modakmakers.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.modakmakers.com/legal/privacy
- group: auth
  href: https://artifacts.apis.io/modak/security/modak-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/modak-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/modak/terms/modak-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/modak-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/modak/privacy/modak-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/modak-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/modak/eligibility/modak-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/modak-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/modak/ai-preferences/modak-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/modak-ai-preferences.yml
created: '2026-07-17'
description: Modak (Modak Makers) is a US consumer fintech that offers a family money-management app built around a free Visa debit card for kids and teens. Parents can assign chores and automate allowance, set savings goals with reward boosts, and use co-parenting tools, gift links, ATM access, bill splitting, and spending controls such as instant alerts, card freeze, and biometric security. Kids earn MBX reward points through daily steps and challenges that convert to pocket money, so they learn to spend, save, and manage money in real life. Modak is delivered as a mobile consumer application and does not publish a public developer API, SDK, or developer portal. Backed by GGV Capital.
image: https://www.modakmakers.com/apple-touch-icon.png
layout: provider
modified: '2026-07-20'
name: Modak
nav: Providers
network: true
overview: 'Modak is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Consumer, Banking, and Debit Cards.


  Modak''s developer surface includes support and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 12.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.69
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/modak/modak-2026-08-07T183911.png
security:
- kind: domain-security
  name: Modak Domain Security
  slug: modak-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: modak
tags:
- Company
- Fintech
- Consumer
- Banking
- Debit Cards
- Kids
- Allowance
- Personal Finance
- Mobile App
website: https://www.modakmakers.com/
---
