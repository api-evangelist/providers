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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/secretsantaraffle-net/llms/secretsantaraffle-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secretsantaraffle-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/secretsantaraffle-net/well-known/secretsantaraffle-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secretsantaraffle-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/secretsantaraffle-net/hosts/secretsantaraffle-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/secretsantaraffle-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/secretsantaraffle-net/vendors/secretsantaraffle-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/secretsantaraffle-net-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://secretsantaraffle.net/press
- group: start
  title: ''
  type: Login
  url: https://secretsantaraffle.net/login
- group: auth
  href: https://artifacts.apis.io/secretsantaraffle-net/security/secretsantaraffle-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secretsantaraffle-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secretsantaraffle.net/
- group: company
  title: ''
  type: Blog
  url: https://secretsantaraffle.net/blog
- group: docs
  title: ''
  type: Documentation
  url: https://secretsantaraffle.net/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secretsantaraffle.net/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secretsantaraffle.net/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://secretsantaraffle.net/contact
created: '2026-11-23'
description: Secret Santa Generator (secretsantaraffle.net) is a UK‑based platform that lets users organise free Secret Santa draws online. Founded in 2018 by Daniel Rosselló, the service supports email, WhatsApp and Telegram notifications, offers wish‑list features, bulk CSV uploads and AI‑assisted draw creation. Over 480,000 draws have been completed for more than 3.9 million participants, with multilingual support and a mobile app. The platform emphasizes privacy, fairness and ease of use, providing free, no‑sign‑up tools for families, schools and businesses.
image: https://secretsantaraffle.net/images/og/ss.png
layout: provider
modified: '2026-11-23'
name: Secret Santa Generator
nav: Providers
network: true
overview: 'Secret Santa Generator is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Secret Santa, Email, WhatsApp, and Multilingual.


  Secret Santa Generator''s developer surface includes engineering blog, documentation, support, and 10 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.9
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Secret Santa Generator Domain Security
  slug: secretsantaraffle-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: secretsantaraffle-net
tags:
- Secret Santa
- Email
- WhatsApp
- Multilingual
website: https://secretsantaraffle.net/
---
