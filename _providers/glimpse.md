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
  url: https://tryglimpse.com
- group: company
  title: ''
  type: Blog
  url: https://www.tryglimpse.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.tryglimpse.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryglimpse.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryglimpse.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/glimpse/security/glimpse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glimpse-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/glimpse/terms/glimpse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/glimpse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/glimpse/privacy/glimpse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/glimpse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/glimpse/eligibility/glimpse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/glimpse-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/glimpse/ai-preferences/glimpse-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/glimpse-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/glimpse/data-license/glimpse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/glimpse-data-license.yml
created: '2026-07-17'
description: Glimpse (legally Dime Campus, Inc.) is an AI-native retail finance platform that automates deductions management, revenue recovery, and cash application for consumer brands and CPG companies. Its AI agents are trained on billions of dollars in retail transactions to track, validate, and dispute invalid deductions, recover trapped cashflow, and match payments faster across retailer accounts. Glimpse reports a 91% dispute win rate, $200M+ in transactions processed, and 100+ hours saved monthly per finance team, and works alongside major retailers including Walmart, Target, Kroger, Walgreens, and Amazon. The San Francisco company serves 200+ consumer brands, raised a $35M Series A, and is backed by 8vc. It is currently an enterprise, contact- sales SaaS with no public self-service API or developer portal.
image: https://cdn.prod.website-files.com/6852e9ba3916be9a10af657f/686d883124fc3e198d5f86bc_img.png
layout: provider
modified: '2026-07-19'
name: Glimpse
nav: Providers
network: true
overview: 'Glimpse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail Finance, Consumer Packaged Goods, Deductions Management, and Accounts Receivable.


  Glimpse''s developer surface includes engineering blog, support, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.94
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/glimpse/glimpse-2026-07-25T215904.png
security:
- kind: domain-security
  name: Glimpse Domain Security
  slug: glimpse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: glimpse
tags:
- Company
- Retail Finance
- Consumer Packaged Goods
- Deductions Management
- Accounts Receivable
- Cash Application
- Revenue Recovery
- AI Agents
- Fintech
website: https://tryglimpse.com
---
