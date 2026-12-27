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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Centific provides AI-driven data platform APIs as described on their documentation site. No machine‑readable contract was found.
  name: Centific API
  slug: centific-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/centific/llms/centific-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/centific-llms.txt
- group: other
  href: https://artifacts.apis.io/centific/hosts/centific-hosts.yml
  title: ''
  type: Hosts
  url: hosts/centific-hosts.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.centific.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.centific.com/company/leadership
- group: auth
  href: https://artifacts.apis.io/centific/security/centific-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/centific-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.centific.com/
- group: company
  title: ''
  type: Blog
  url: https://www.centific.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.centific.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.centific.com/legal/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/centific/terms/centific-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/centific-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/centific/privacy/centific-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/centific-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/centific/eligibility/centific-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/centific-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/centific/ai-preferences/centific-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/centific-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/centific/data-license/centific-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/centific-data-license.yml
coverage:
  checked: '2026-10-07'
  detail: Documentation page https://www.centific.com/docs returns 404 and the site is a Framer‑generated JS site with no machine‑readable spec.
  evidence:
  - status: 404
    url: https://www.centific.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-07'
description: Centific provides AI-driven data platforms and services, including a data marketplace, data canvas, AI data foundry, and OneForma for multilingual AI. It helps enterprises build, train, and deploy AI models with tools for data collection, RL environments, model safety, and localization. The company offers expert networks and consulting to accelerate AI initiatives across industries.
image: https://framerusercontent.com/assets/Kzb5hfr9FUWxYUvF4oY6qwQ8nTU.png
layout: provider
modified: '2026-10-07'
name: Centific
nav: Providers
network: true
overview: 'Centific is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Data Marketplace, Enterprise AI, Machine Learning, and Company.


  Centific''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 13.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.02
  coverage:
    artifact_dirs: 14
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 13.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/centific/centific-2026-11-03T123728.png
security:
- kind: domain-security
  name: Centific Domain Security
  slug: centific-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: centific
tags:
- Artificial Intelligence
- Data Marketplace
- Enterprise AI
- Machine Learning
- Company
website: https://www.centific.com/
---
