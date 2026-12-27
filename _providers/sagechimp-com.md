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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API reference for SageChimp platform
  name: SageChimp API
  slug: sagechimp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sagechimp-com/plans/sagechimp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sagechimp-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/sagechimp-com/llms/sagechimp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sagechimp-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sagechimp-com/well-known/sagechimp-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sagechimp-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sagechimp-com/hosts/sagechimp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sagechimp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sagechimp-com/vendors/sagechimp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sagechimp-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.sagechimp.com/sign-in
- group: auth
  href: https://artifacts.apis.io/sagechimp-com/security/sagechimp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sagechimp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sagechimp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.sagechimp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sagechimp.com/pricing
- group: company
  title: ''
  type: About
  url: https://www.sagechimp.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.sagechimp.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sagechimp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sagechimp.com/privacy
created: '2026-11-23'
description: SageChimp provides a free platform for readers to import and manage their personal library, discover books, and receive personalized recommendations. It offers authors and publishers optional paid tools for campaigns, giveaways, and promotions, while keeping the core reading experience completely free and ad‑free. The service emphasizes data privacy, not selling user data, and supports community features like book clubs and forums.
image: https://www.sagechimp.com/opengraph-image?6c5a352d3b47afd6
layout: provider
modified: '2026-11-23'
name: SageChimp
nav: Providers
network: true
overview: 'SageChimp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Books, Recommendations, and Community.


  SageChimp''s developer surface includes documentation, pricing, engineering blog, and 11 more developer resources.'
plans:
- name: SageChimp Plans Pricing
  plan_count: 6
  slug: sagechimp-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 20.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SageChimp Domain Security
  slug: sagechimp-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sagechimp-com
tags:
- Books
- Recommendations
- Community
website: https://sagechimp.com/
---
