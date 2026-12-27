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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/pechincha-ai/llms/pechincha-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pechincha-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/pechincha-ai/hosts/pechincha-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pechincha-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/pechincha-ai/vendors/pechincha-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pechincha-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/pechincha-ai/security/pechincha-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pechincha-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pechincha.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pechincha.ai/desenvolvedores
- group: docs
  title: ''
  type: Documentation
  url: https://pechincha.ai/desenvolvedores
- group: docs
  title: ''
  type: APIReference
  url: https://pechincha.ai/desenvolvedores
- group: start
  title: ''
  type: GettingStarted
  url: https://pechincha.ai/comercial
- group: operate
  title: ''
  type: Support
  url: https://pechincha.ai/fale-conosco
- group: company
  title: ''
  type: Blog
  url: https://pechincha.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/pechincha-ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pechincha.ai/termos-de-uso
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pechincha.ai/politica-de-privacidade
- group: commercial
  title: ''
  type: Pricing
  url: https://pechincha.ai/comercial
created: '2026-11-20'
description: Pechincha.ai is a Brazilian aggregator of online store promotions, offering price history, discount verification, and personalized alerts. It provides a free, read‑only API for AI agents to search deals, retrieve price histories, and access coupon information without requiring authentication.
image: https://pechincha.ai/images/logo-full-yellow.png
layout: provider
modified: '2026-11-20'
name: Pechincha.ai
nav: Providers
network: true
overview: 'Pechincha.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Discounts, Price History, Brazil, and Aggregator.


  Pechincha.ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 9 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 20.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.44
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: derived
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
security:
- kind: domain-security
  name: Pechincha.ai Domain Security
  slug: pechincha-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pechincha-ai
tags:
- E-Commerce
- Discounts
- Price History
- Brazil
- Aggregator
website: https://pechincha.ai/
---
