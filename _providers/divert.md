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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Divert provides a platform for managing food waste and renewable resource services.
  name: Divert API
  slug: divert-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/divert/llms/divert-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/divert-llms.txt
- group: agent
  href: https://artifacts.apis.io/divert/well-known/divert-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/divert-well-known.yml
- group: other
  href: https://artifacts.apis.io/divert/hosts/divert-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/divert-hosts.yml
- group: other
  href: https://artifacts.apis.io/divert/vendors/divert-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/divert-vendors.yml
- group: auth
  href: https://artifacts.apis.io/divert/security/divert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/divert-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://divertinc.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://divertinc.com/our-solutions/
- group: docs
  title: ''
  type: APIReference
  url: https://divertinc.com/our-api/
- group: start
  title: ''
  type: GettingStarted
  url: https://divertinc.com/our-blog/
- group: operate
  title: ''
  type: Support
  url: https://divertinc.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://divertinc.com/our-blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://divertinc.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://divertinc.com/terms-of-service
- group: commercial
  title: ''
  type: Pricing
  url: https://divertinc.com/our-solutions/
- group: operate
  title: ''
  type: Roadmap
  url: https://divertinc.com/food-waste-legislative-tracker/
- group: company
  title: ''
  type: Website
  url: https://divertinc.com
coverage:
  checked: '2026-12-21'
  detail: Divert's website provides no machine-readable API specification despite public pages.
  evidence:
  - status: 200
    url: https://divertinc.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: Divert is a circular infrastructure company protecting the value of food. It operates a nationwide platform of technologies and solutions that prevent food waste by processing surplus food into renewable natural gas, fertilizers, and other resources, while offering data-driven insights and services to clients across the food supply chain.
image: https://divertinc.com/wp-content/uploads/2024/11/melissa-belanger-usE0kpV-yLo-unsplash-1024x683.jpg
layout: provider
modified: '2026-11-30'
name: Divert
nav: Providers
network: true
overview: 'Divert is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Tech, Sustainability, Circular Economy, and Waste Reduction.


  Divert''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 10 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 20.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 20.3
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Divert Domain Security
  slug: divert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: divert
tags:
- Company
- Food Tech
- Sustainability
- Circular Economy
- Waste Reduction
- Infrastructure
website: https://divertinc.com
---
