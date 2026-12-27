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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to ResonanceMetrics GEO monitoring and AI visibility data. Documentation is available at the pricing page, but no machine‑readable contract was found.
  name: ResonanceMetrics API
  slug: resonancemetrics-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/resonancemetrics-com/plans/resonancemetrics-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resonancemetrics-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/resonancemetrics-com/llms/resonancemetrics-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resonancemetrics-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/resonancemetrics-com/well-known/resonancemetrics-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/resonancemetrics-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/resonancemetrics-com/hosts/resonancemetrics-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resonancemetrics-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/resonancemetrics-com/vendors/resonancemetrics-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resonancemetrics-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.resonancemetrics.com/fr/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.resonancemetrics.com/en/release-notes
- group: auth
  href: https://artifacts.apis.io/resonancemetrics-com/security/resonancemetrics-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resonancemetrics-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resonancemetrics.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.resonancemetrics.com/en/
- group: company
  title: ''
  type: About
  url: https://www.resonancemetrics.com/en/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.resonancemetrics.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.resonancemetrics.com/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.resonancemetrics.com/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.resonancemetrics.com/en/legal/privacy
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was discovered despite public documentation pages.
  evidence:
  - status: 200
    url: https://www.resonancemetrics.com/en/pricing
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ResonanceMetrics helps e‑commerce businesses and agencies optimize their visibility in AI engines. By measuring how products appear in generative AI recommendations and providing actionable insights, the platform enables companies to improve AI‑driven acquisition and conversion. Their mission is to make AI visibility measurable and actionable, offering transparent pricing, quick setup, and tools to close the gap between data and impact.
image: https://www.resonancemetrics.com/images/marketing/og-home.png
layout: provider
modified: '2026-11-23'
name: ResonanceMetrics
nav: Providers
network: true
overview: 'ResonanceMetrics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Generative Engine Optimisation, Agentic Product Optimisation, AI Visibility, E-Commerce, and Professional Services.


  ResonanceMetrics'' developer surface includes changelog, documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: ResonanceMetrics Plans Pricing
  plan_count: 5
  slug: resonancemetrics-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ResonanceMetrics Domain Security
  slug: resonancemetrics-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resonancemetrics-com
tags:
- Generative Engine Optimisation
- Agentic Product Optimisation
- AI Visibility
- E-Commerce
- Professional Services
website: https://resonancemetrics.com/
---
