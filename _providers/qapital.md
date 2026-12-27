---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://www.qapital.com/
- group: company
  title: ''
  type: Blog
  url: https://www.qapital.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.qapital.com/en/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qapital
- group: commercial
  title: ''
  type: Pricing
  url: https://www.qapital.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.qapital.com/download/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qapital.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qapital.com/terms/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.qapital.com/security/
- group: commercial
  href: https://artifacts.apis.io/qapital/plans/qapital-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qapital-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/qapital/rate-limits/qapital-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/qapital-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/qapital/security/qapital-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qapital-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qapital/security/qapital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qapital-domain-security.yml
- group: build
  href: https://artifacts.apis.io/qapital/integrations/qapital-ifttt.yml
  title: ''
  type: Integrations
  url: integrations/qapital-ifttt.yml
- group: agent
  href: https://artifacts.apis.io/qapital/llms/qapital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qapital-llms.txt
- group: design
  href: https://artifacts.apis.io/qapital/conformance/qapital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qapital-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/qapital/terms/qapital-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qapital-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qapital/privacy/qapital-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qapital-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qapital/compliance/qapital-compliance.yml
  title: ''
  type: Attestations
  url: compliance/qapital-compliance.yml
- group: other
  href: https://artifacts.apis.io/qapital/eligibility/qapital-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qapital-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/qapital/ai-preferences/qapital-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/qapital-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/qapital/data-license/qapital-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qapital-data-license.yml
coverage:
  checked: '2026-08-26'
  detail: 'Qapital ships only an end-user mobile membership app: developer.qapital.com and docs.qapital.com do not resolve at all, its sitemap lists no developer, docs or API page, and its own api.qapital.com host answers every anonymous request — /openapi.json, /swagger.json, /graphql, /docs and every /.well-known/ path — with HTTP 503 Service Unavailable, because it is the private backend for the iOS and Android apps rather than a published product.'
  evidence:
  - status: 503
    url: https://api.qapital.com/openapi.json
  - status: 404
    url: https://www.qapital.com/openapi.json
  - status: 0
    url: https://developer.qapital.com/
  - status: 404
    url: https://www.qapital.com/.well-known/agent-card.json
  - status: 200
    url: https://ifttt.com/qapital
  reason: no-developer-program
  state: none
created: '2026-08-26'
description: 'Qapital is a consumer personal-finance company founded in 2013 — "born in Stockholm, raised in New York City" — that packages saving, spending, investing and budgeting into a single mobile membership app built on behavioral-economics research. Its Rules engine automates transfers into user-defined Goals (round-ups, guilty pleasure, payday divvy, freelancer tax set-aside and activity-triggered saves), a Dream Team feature lets two people save collaboratively, Qapital Invest offers risk-weighted portfolios through SEC-registered advisory and brokerage partners, and a Qapital Visa debit card and Spending account run on FDIC-member partner banking. The company reports 3.5m+ app downloads and roughly $3B collectively saved by members. Qapital sells a subscription — Basic, Complete and Premier tiers — rather than a developer product: it publishes no developer portal, no API reference and no machine-readable contract of any kind. The only public automation surface it offers is a Qapital
  service on IFTTT (four triggers, three queries, one action), and its own api.qapital.com host answers anonymous requests with HTTP 503.'
image: https://www.qapital.com/images/qapital_share.png
layout: provider
modified: '2026-08-26'
name: Qapital
nav: Providers
network: true
overview: 'Qapital is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Finance, Savings, Banking, and Investing.


  Qapital''s developer surface includes engineering blog, support, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Qapital Plans Pricing
  plan_count: 3
  slug: qapital-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 0
  name: Qapital Rate Limits
  slug: qapital-rate-limits
score:
  band: thin
  composite: 28.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 20.4
      score: 18.0
      weight: 0.15
    base: 28.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 93.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 28.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 18.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/qapital/qapital-2026-09-02T152409.png
security:
- kind: domain-security
  name: Qapital Domain Security
  slug: qapital-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Qapital Trust Center
  slug: qapital-trust-center
  summary_line: SOC 2 Type I
slug: qapital
tags:
- Company
- Personal Finance
- Savings
- Banking
- Investing
- Budgeting
- Fintech
- Consumer Applications
- Behavioral Economics
- Mobile Banking
website: https://www.qapital.com/
---
