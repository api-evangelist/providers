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
api_count: 1
apis:
- description: Greta.sh provides AI‑powered content generation and no‑code app builder services.
  name: greta-sh API
  slug: greta-sh-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/greta-sh/plans/greta-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/greta-sh-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/greta-sh/llms/greta-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/greta-sh-llms.txt
- group: other
  href: https://artifacts.apis.io/greta-sh/hosts/greta-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/greta-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/greta-sh/vendors/greta-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/greta-sh-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.greta.sh/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.greta.sh/privacy-policy
- group: auth
  href: https://artifacts.apis.io/greta-sh/security/greta-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/greta-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://greta.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://www.greta.sh/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.greta.sh/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.greta.sh/blog
- group: operate
  title: ''
  type: Support
  url: https://www.greta.sh/contact-us
coverage:
  checked: '2026-11-10'
  detail: Documentation exists but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or gRPC spec was found.
  evidence:
  - status: 200
    url: https://www.greta.sh/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Greta.sh is an AI-powered no‑code app builder and marketplace platform that lets users create, host, and grow websites and web applications automatically. It offers a prompt‑driven interface, AI‑assisted design, and a marketplace of templates and integrations, targeting founders, designers, marketers, and developers looking to launch digital products quickly without coding.
image: https://www.greta.sh/og-image.png
layout: provider
modified: '2026-11-10'
name: Greta.sh
nav: Providers
network: true
overview: 'Greta.sh is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, No-Code, Website Builder, Marketplace, and Platform.


  Greta.sh''s developer surface includes documentation, pricing, engineering blog, support, and 8 more developer resources.'
plans:
- name: Greta.sh Plans Pricing
  plan_count: 4
  slug: greta-sh-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 19.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.83
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/greta-sh/greta-sh-2026-12-08T213302.png
security:
- kind: domain-security
  name: Greta.sh Domain Security
  slug: greta-sh-domain-security
  summary_line: TLSv1.3 · DMARC
slug: greta-sh
tags:
- Artificial Intelligence
- No-Code
- Website Builder
- Marketplace
- Platform
website: https://greta.sh/
---
