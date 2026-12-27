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
  url: https://livelyme.com
- group: commercial
  title: ''
  type: Pricing
  url: https://livelyme.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://livelyme.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.livelyme.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.livelyme.com/hc/en-us
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.livelyme.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livelyme.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livelyme.com/terms-and-conditions
- group: auth
  title: ''
  type: SecurityTxt
  url: https://secure.livelyme.com/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/lively/well-known/lively-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lively-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lively/security/lively-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lively-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://secure.livelyme.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/lively/security/lively-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lively-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lively/terms/lively-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lively-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lively/privacy/lively-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lively-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lively/compliance/lively-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lively-compliance.yml
- group: other
  href: https://artifacts.apis.io/lively/eligibility/lively-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lively-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lively/ai-preferences/lively-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lively-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lively/data-license/lively-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lively-data-license.yml
created: '2026-07-17'
description: Lively is a fintech-healthtech company that provides modern, cloud-based Health Savings Accounts (HSA) alongside Flexible Spending Accounts (FSA), Health Reimbursement Arrangements (HRA), COBRA, and commuter benefits for individuals, families, employers, benefits administrators, and third-party administrators. Lively pairs interest-bearing and investment-enabled HSAs (via a Schwab Health Savings Brokerage Account and a guided HSA portfolio) with an employer dashboard for contributions and administration, positioning itself around transparent, zero-hidden-fee pricing. Backed by Costanoa Ventures and GGV Capital, Lively integrates with benefit administration platforms and third-party administrators but does not currently publish a public developer API or developer portal; integration is handled through its sales and partnerships channels. This profile was surfaced as a VC-portfolio lead and enriched by the API Evangelist pipeline from Lively's public web surface.
image: https://livelyme.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Lively
nav: Providers
network: true
overview: 'Lively is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Health Tech, Health Savings Account, and HSA.


  Lively''s developer surface includes pricing, engineering blog, support, and 16 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 16.6
      score: 24.8
      weight: 0.15
    base: 18.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.36
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 4.8
  previous_composite: 19.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lively/lively-2026-07-25T225358.png
security:
- kind: domain-security
  name: Lively Domain Security
  slug: lively-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lively Vulnerability Disclosure
  slug: lively-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lively
tags:
- Company
- Fintech
- Health Tech
- Health Savings Account
- HSA
- FSA
- Employee Benefits
- Financial Services
- Insurance
website: https://livelyme.com
---
