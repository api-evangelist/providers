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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/getfinn-us/plans/getfinn-us-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getfinn-us-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getfinn-us/llms/getfinn-us-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getfinn-us-llms.txt
- group: other
  href: https://artifacts.apis.io/getfinn-us/hosts/getfinn-us-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getfinn-us-hosts.yml
- group: build
  href: https://artifacts.apis.io/getfinn-us/integrations/getfinn-us-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/getfinn-us-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getfinn-us/vendors/getfinn-us-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getfinn-us-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getfinn-us/security/getfinn-us-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getfinn-us-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getfinn.us/
- group: company
  title: ''
  type: About
  url: https://getfinn.us/about/
- group: company
  title: ''
  type: Blog
  url: https://getfinn.us/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://getfinn.us/learn/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://getfinn.us/support/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://getfinn.us/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://getfinn.us/support/pricing/
- group: auth
  title: ''
  type: Security
  url: https://getfinn.us/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getfinn.us/privacy/
- group: commercial
  title: ''
  type: Legal
  url: https://getfinn.us/legal/
- group: other
  title: ''
  type: Leadership
  url: https://getfinn.us/companies/team/
- group: company
  title: ''
  type: Careers
  url: https://getfinn.us/careers/
- group: other
  title: ''
  type: MobileApp
  url: https://apps.apple.com/us/app/finn-ai-wealth-manager/id6473599514
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getfinnnow
- group: other
  title: ''
  type: X
  url: https://x.com/getfinnnow
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@getfinnnow
created: '2026-12-16'
description: Finn is an AI wealth manager for individuals. Users connect their financial accounts and Finn monitors their whole financial life across investing, cash, taxes and debt, surfacing clear recommended moves that the user approves. Finn is a brand of Get Moving, Inc., an SEC-registered investment adviser (CRD 329172), and is backed by Y Combinator. It is offered through its website and an iOS app; no public developer API is published.
image: https://getfinn.us/opengraph-image.png
layout: provider
modified: '2026-12-16'
name: Finn
nav: Providers
network: true
overview: 'Finn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Wealth Management, Personal Finance, and Investing.


  Finn''s developer surface includes engineering blog, documentation, getting-started guide, support, pricing, legal docs, YouTube channel, and 15 more developer resources.'
plans:
- name: Finn Plans Pricing
  plan_count: 4
  slug: getfinn-us-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 0
  name: Finn Rate Limits
  slug: getfinn-us-rate-limits
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 15.1
      score: 11.2
      weight: 0.15
    base: 21.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.6
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Finn Domain Security
  slug: getfinn-us-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getfinn-us
tags:
- Company
- Artificial Intelligence
- Wealth Management
- Personal Finance
- Investing
- Fintech
- Financial Planning
website: https://getfinn.us/
---
