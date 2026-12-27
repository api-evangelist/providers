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
- description: API for Opinew platform as described in the Getting Started docs.
  name: Opinew API
  slug: opinew-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/opinew/plans/opinew-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opinew-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/opinew/hosts/opinew-hosts.yml
  title: ''
  type: Hosts
  url: hosts/opinew-hosts.yml
- group: other
  href: https://artifacts.apis.io/opinew/vendors/opinew-vendors.yml
  title: ''
  type: Vendors
  url: vendors/opinew-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://www.opinew.com/help-center/article-categories/getting-started/
- group: docs
  title: ''
  type: Documentation
  url: https://help.opinew.com/
- group: auth
  href: https://artifacts.apis.io/opinew/security/opinew-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opinew-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.opinew.com
coverage:
  checked: '2026-12-17'
  detail: The provider's documentation is public HTML but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://help.opinew.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Opinew provides a Shopify app that imports product reviews from multiple sources, displays them on store pages, and automates review request flows. The platform offers features such as AI‑assisted review analysis, customizable widgets, migration tools, and integration with email marketing services. It aims to boost conversion rates and reduce returns by showcasing authentic customer feedback, while giving merchants control over moderation and display options.
layout: provider
modified: '2026-12-17'
name: Opinew
nav: Providers
network: true
overview: 'Opinew is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Reviews, Shopify, Artificial Intelligence, and Marketing.


  Opinew''s developer surface includes getting-started guide, documentation, and 5 more developer resources.'
plans:
- name: Opinew Plans Pricing
  plan_count: 3
  slug: opinew-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Opinew Domain Security
  slug: opinew-domain-security
  summary_line: TLSv1.3 · DMARC
slug: opinew
tags:
- E-Commerce
- Reviews
- Shopify
- Artificial Intelligence
- Marketing
website: https://www.opinew.com
---
