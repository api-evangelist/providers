---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Nombrio provides a free brand name viability checker API documented at the Guides page.
  name: Nombrio API
  slug: nombrio-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/nombrio-com/plans/nombrio-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nombrio-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/nombrio-com/llms/nombrio-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nombrio-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nombrio-com/well-known/nombrio-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nombrio-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nombrio-com/hosts/nombrio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nombrio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nombrio-com/vendors/nombrio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nombrio-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://nombrio.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://dev.nombrio.com/
- group: auth
  href: https://artifacts.apis.io/nombrio-com/security/nombrio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nombrio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nombrio.com/
- group: company
  title: ''
  type: About
  url: https://nombrio.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nombrio.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nombrio.com/terms
- group: company
  title: ''
  type: Blog
  url: https://nombrio.com/blog
coverage:
  checked: '2026-11-19'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the provider's hosts.
  evidence:
  - status: 404
    url: https://nombrio.com/openapi.json
  - status: 404
    url: https://api.nombrio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Nombrio provides a free brand name viability checker that combines trademark screening, domain availability, and social‑handle checks. It helps founders, indie hackers, and agencies quickly validate name ideas without signing up, offering AI‑generated suggestions and detailed reports. The service covers US, EU, and UK trademark registers, checks .com domains and major social platforms, and offers paid clearance reports for deeper analysis.
image: https://nombrio.com/og-default.png
layout: provider
modified: '2026-11-19'
name: Nombrio
nav: Providers
network: true
overview: 'Nombrio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Brands, Naming, Trademarks, Domain, and Social.


  Nombrio''s developer surface includes pricing, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Nombrio Plans Pricing
  plan_count: 2
  slug: nombrio-com-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.69
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: unknown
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
  name: Nombrio Domain Security
  slug: nombrio-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: nombrio-com
tags:
- Brands
- Naming
- Trademarks
- Domain
- Social
website: https://nombrio.com/
---
