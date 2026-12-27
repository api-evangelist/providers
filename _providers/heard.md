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
    mcp_server: verified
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
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/heard/security/heard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinheard.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.joinheard.com/how-it-works
- group: operate
  title: ''
  type: Support
  url: https://support.joinheard.com/hc/en-us
- group: commercial
  title: ''
  type: Pricing
  url: https://www.joinheard.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.joinheard.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.joinheard.com/resources/articles
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinheard.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinheard.com/privacy
- group: agent
  href: https://artifacts.apis.io/heard/llms/heard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heard-llms.txt
- group: commercial
  href: https://artifacts.apis.io/heard/terms/heard-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heard-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heard/privacy/heard-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heard-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heard/eligibility/heard-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/heard-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/heard/ai-preferences/heard-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/heard-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/heard/data-license/heard-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heard-data-license.yml
created: '2026-07-17'
description: Heard (Heard Technologies, Inc.) is the financial management platform built specifically for therapists and wellness practitioners in private practice. Founded in 2019 and based in Seattle, Washington, Heard pairs easy-to-use software with a dedicated human team to handle bookkeeping, taxes, payroll, and business banking in a single subscription, so licensed mental health and allied health clinicians can focus on their clients. Heard serves solo and single-owner group practices across the United States, from newer sole proprietors to established S corporations, and connects with tools practices already use such as SimplePractice, TherapyNotes, Headway, Jane App, Stripe, and Square. Heard exposes no public developer API; this API Evangelist profile captures the company identity, its public web properties, and the published llms.txt.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/heard.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.joinheard.com over HTTP.
  name: Heard MCP Server
  slug: heard
modified: '2026-07-19'
name: Heard
nav: Providers
network: true
overview: 'Heard is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Bookkeeping, Accounting, and Tax.


  Heard''s developer surface includes getting-started guide, support, pricing, signup flow, engineering blog, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.02
      facet: regulatory
      mean: 20.4
      score: 6.9
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.61
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heard/heard-2026-07-25T220845.png
security:
- kind: domain-security
  name: Heard Domain Security
  slug: heard-domain-security
  summary_line: TLSv1.3 · DMARC
slug: heard
tags:
- Company
- Fintech
- Bookkeeping
- Accounting
- Tax
- Payroll
- Banking
- Financial Services
- Therapists
- Private Practice
- Mental Health
website: https://www.joinheard.com/
---
