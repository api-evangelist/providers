---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
- group: other
  href: https://artifacts.apis.io/anylist/vendors/anylist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anylist-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/anylist/plans/anylist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/anylist-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/anylist/conformance/anylist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/anylist-conformance.yml
- group: other
  href: https://artifacts.apis.io/anylist/hosts/anylist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anylist-hosts.yml
- group: build
  href: https://artifacts.apis.io/anylist/integrations/anylist-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/anylist-integration-edges.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.anylist.com/
- group: auth
  href: https://artifacts.apis.io/anylist/security/anylist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anylist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anylist.com
- group: operate
  title: ''
  type: Support
  url: https://help.anylist.com
- group: start
  title: ''
  type: GettingStarted
  url: https://help.anylist.com/articles/getting-started
- group: company
  title: ''
  type: Blog
  url: https://blog.anylist.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.anylist.com/features
- group: start
  title: ''
  type: Login
  url: https://www.anylist.com/account
- group: company
  title: ''
  type: Newsroom
  url: https://www.anylist.com/press
- group: operate
  title: ''
  type: Contact
  url: https://www.anylist.com/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anylist.com/privacy
created: '2026-12-09'
description: AnyList, made by Purple Cover, Inc., is a consumer app for creating and sharing grocery shopping lists, collecting and organizing recipes, and planning meals. It is free to download for iOS and Android, with a web app for Mac and PC, and has an optional paid upgrade called AnyList Complete (individual and household plans) that unlocks premium features. Backed by Y Combinator. AnyList does not publish a public developer API or developer documentation; its help center, blog and press pages are the published resources.
image: https://www.anylist.com/static/website/images/footer_logo.png
layout: provider
modified: '2026-12-09'
name: AnyList
nav: Providers
network: true
overview: 'AnyList is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Grocery Lists, Shopping Lists, Recipes, and Meal Planning.


  AnyList''s developer surface includes documentation, support, getting-started guide, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: AnyList Plans Pricing
  plan_count: 2
  slug: anylist-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: AnyList Rate Limits
  slug: anylist-rate-limits
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 19.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AnyList Domain Security
  slug: anylist-domain-security
  summary_line: TLSv1.3 · DMARC
slug: anylist
tags:
- Company
- Grocery Lists
- Shopping Lists
- Recipes
- Meal Planning
- Consumer App
- Mobile App
website: https://www.anylist.com
---
