---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for AskAI platform providing AI chat services
  name: AskAI API
  slug: askai-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/askais-com/plans/askais-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/askais-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/askais-com/changelog/askais-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/askais-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/askais-com/llms/askais-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/askais-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/askais-com/well-known/askais-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/askais-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/askais-com/hosts/askais-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/askais-com-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://askais.com/en/changelog
- group: auth
  href: https://artifacts.apis.io/askais-com/security/askais-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/askais-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://askais.com/
- group: docs
  title: ''
  type: Documentation
  url: https://askais.com/en/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://askais.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://askais.com/en/blog
- group: start
  title: ''
  type: SignUp
  url: https://askais.com/en/signup
- group: start
  title: ''
  type: Login
  url: https://askais.com/en/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://askais.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://askais.com/en/privacy
- group: commercial
  href: https://artifacts.apis.io/askais-com/terms/askais-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/askais-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/askais-com/privacy/askais-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/askais-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/askais-com/eligibility/askais-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/askais-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/askais-com/ai-preferences/askais-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/askais-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/askais-com/data-license/askais-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/askais-com-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Docs are served as JavaScript‑rendered pages, no machine‑readable spec was found.
  evidence:
  - status: 404
    url: https://api.askais.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: MiniCode LLC, operating under the brand telmini, provides AI-powered live chat and customer support solutions for websites and apps. Their platform combines AI-driven automated responses with human takeover, ensuring quick, multilingual assistance. MiniCode emphasizes data privacy, secure encryption, and isolated workspaces, serving businesses of all sizes with flexible pricing plans and a free tier for small teams.
image: https://telmini.com/en/opengraph-image
layout: provider
modified: '2026-11-01'
name: MiniCode LLC
nav: Providers
network: true
overview: 'MiniCode LLC is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Customer Service, Live Chat, Multilingual, and Software-as-a-Service.


  MiniCode LLC''s developer surface includes changelog, documentation, pricing, engineering blog, signup flow, and 15 more developer resources.'
plans:
- name: MiniCode LLC Plans Pricing
  plan_count: 3
  slug: askais-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 25.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.87
  coverage:
    artifact_dirs: 18
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/askais-com/askais-com-2026-12-08T192942.png
security:
- kind: domain-security
  name: MiniCode LLC Domain Security
  slug: askais-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: askais-com
tags:
- Artificial Intelligence
- Customer Service
- Live Chat
- Multilingual
- Software-as-a-Service
website: https://askais.com/
---
