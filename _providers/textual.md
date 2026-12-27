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
- group: other
  href: https://artifacts.apis.io/textual/hosts/textual-hosts.yml
  title: ''
  type: Hosts
  url: hosts/textual-hosts.yml
- group: other
  href: https://artifacts.apis.io/textual/vendors/textual-vendors.yml
  title: ''
  type: Vendors
  url: vendors/textual-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.textual.ai/d/auth/login
- group: auth
  href: https://artifacts.apis.io/textual/security/textual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textual-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://textual.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://textual.ai/api-and-integration
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.textual.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://textual.ai/platform
- group: company
  title: ''
  type: Blog
  url: https://textual.ai/category/news/
created: '2026-10-21'
description: Textual.ai provides generative AI solutions for e‑commerce, offering AI agents, product data enrichment, custom model training, translations, and API integrations to automate and enhance online retail experiences. Their platform enables businesses to leverage large language models for product information management, multilingual content, and AI‑driven automation across the shopping journey.
layout: provider
modified: '2026-10-21'
name: Textual.ai
nav: Providers
network: true
overview: 'Textual.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, E-Commerce, Generative AI, and Automation.


  Textual.ai''s developer surface includes documentation, getting-started guide, engineering blog, and 6 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.53
      facet: regulatory
      mean: 17.9
      score: 1.0
      weight: 0.15
    base: 13.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.57
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 10.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/textual/textual-2026-11-03T144519.png
security:
- kind: domain-security
  name: Textual.ai Domain Security
  slug: textual-domain-security
  summary_line: TLSv1.3
slug: textual
tags:
- Company
- Artificial Intelligence
- E-Commerce
- Generative AI
- Automation
website: https://textual.ai/
---
