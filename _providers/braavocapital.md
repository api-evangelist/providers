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
- description: Integrated financing for mobile growth API (documentation site)
  name: Braavo Capital API
  slug: braavo-capital-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/braavocapital/llms/braavocapital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/braavocapital-llms.txt
- group: auth
  href: https://artifacts.apis.io/braavocapital/well-known/braavocapital-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/braavocapital-support-security.txt
- group: agent
  href: https://artifacts.apis.io/braavocapital/well-known/braavocapital-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/braavocapital-well-known.yml
- group: other
  href: https://artifacts.apis.io/braavocapital/hosts/braavocapital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/braavocapital-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.getbraavo.com/sign-up?int_src=getbraavo.com&int_med=fund_me
- group: auth
  href: https://artifacts.apis.io/braavocapital/security/braavocapital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/braavocapital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getbraavo.com
- group: company
  title: ''
  type: Blog
  url: https://www.getbraavo.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.getbraavo.com/funding-pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getbraavo.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getbraavo.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://support.getbraavo.com/en/collections/2257420-faq
- group: commercial
  href: https://artifacts.apis.io/braavocapital/terms/braavocapital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/braavocapital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/braavocapital/privacy/braavocapital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/braavocapital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/braavocapital/eligibility/braavocapital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/braavocapital-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/braavocapital/ai-preferences/braavocapital-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/braavocapital-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/braavocapital/data-license/braavocapital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/braavocapital-data-license.yml
coverage:
  checked: '2026-10-03'
  detail: The API documentation site renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://www.getbraavo.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-03'
description: Braavocapital, operating as Braavo Capital, provides on‑demand funding for mobile apps and games. It offers financing solutions such as app‑store payout advances, user‑acquisition financing, and financial analytics, enabling developers to scale growth without giving up equity. Since 2015, Braavo has funded over 10,000 apps with $2 billion invested, supporting a portfolio that includes popular consumer apps and games.
image: https://www-static.getbraavo.com/wp-content/uploads/2026/04/Braavo-Capital.png
layout: provider
modified: '2026-10-03'
name: Braavocapital
nav: Providers
network: true
overview: 'Braavocapital is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Funding, Mobile App, and Gaming.


  Braavocapital''s developer surface includes signup flow, engineering blog, pricing, support, and 13 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.07
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 18.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/braavocapital/braavocapital-2026-11-03T122425.png
security:
- kind: domain-security
  name: Braavocapital Domain Security
  slug: braavocapital-domain-security
  summary_line: TLSv1.3 · DMARC
slug: braavocapital
tags:
- Company
- Fintech
- Funding
- Mobile App
- Gaming
website: https://www.getbraavo.com
---
