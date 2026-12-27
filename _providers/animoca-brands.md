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
  href: https://artifacts.apis.io/animoca-brands/security/animoca-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/animoca-brands-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/animoca-brands/well-known/animoca-brands-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/animoca-brands-well-known.yml
- group: other
  href: https://artifacts.apis.io/animoca-brands/well-known/animoca-brands-agents.json
  title: ''
  type: AIPREF
  url: well-known/animoca-brands-agents.json
- group: agent
  href: https://artifacts.apis.io/animoca-brands/llms/animoca-brands-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/animoca-brands-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.animocabrands.com
- group: company
  title: ''
  type: Blog
  url: https://www.animocabrands.com/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policy.animocabrands.com/privacy-policy-website
- group: commercial
  title: ''
  type: TermsOfService
  url: https://policy.animocabrands.com/terms-of-use-for-non-apple-platforms
- group: commercial
  href: https://artifacts.apis.io/animoca-brands/terms/animoca-brands-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/animoca-brands-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/animoca-brands/privacy/animoca-brands-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/animoca-brands-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/animoca-brands/eligibility/animoca-brands-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/animoca-brands-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/animoca-brands/ai-preferences/animoca-brands-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/animoca-brands-ai-preferences.yml
created: '2026-07-17'
description: Animoca Brands is a Web3 company focused on advancing digital property rights and building the open metaverse through blockchain technology, gaming, and digital assets. Founded in Hong Kong, the company operates a portfolio of consumer products including The Sandbox, Moca Network (digital identity), Open Campus (education), and Anichess, alongside institutional offerings such as Anchorpoint Financial (stablecoins and real-world assets) and NUVA (treasury management). Animoca Brands is also one of the most active investors in Web3, backing 600+ builders across gaming, infrastructure, real-world assets, and digital-ownership platforms. This profile was surfaced as a portfolio company of the SoftBank Vision Fund and added to the API Evangelist network; Animoca operates primarily as a holding and investment company and does not publish a first-party public developer API.
image: https://cdn.prod.website-files.com/694b47ff8f3088ab9288889c/694b47ff8f3088ab928888ff_logo.svg
layout: provider
modified: '2026-07-17'
name: Animoca Brands
nav: Providers
network: true
overview: 'Animoca Brands is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Web3, Blockchain, and Gaming.


  Animoca Brands'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.3
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 11.3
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
screenshot: https://apis.io/screenshots/animoca-brands/animoca-brands-2026-07-25T200244.png
security:
- kind: domain-security
  name: Animoca Brands Domain Security
  slug: animoca-brands-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: animoca-brands
tags:
- Company
- Consumer
- Web3
- Blockchain
- Gaming
- Metaverse
- Digital Assets
- Cryptocurrency
- Investment
website: https://www.animocabrands.com
---
