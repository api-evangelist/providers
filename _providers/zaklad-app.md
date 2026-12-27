---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- description: API for zaklad design system, documented at https://zaklad.app/docs
  name: zaklad Design System API
  slug: zaklad-design-system-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/zaklad-app/plans/zaklad-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zaklad-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zaklad-app/llms/zaklad-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zaklad-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/zaklad-app/well-known/zaklad-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zaklad-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/zaklad-app/hosts/zaklad-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zaklad-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/zaklad-app/vendors/zaklad-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zaklad-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zaklad-app/security/zaklad-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaklad-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zaklad.app/
- group: docs
  title: ''
  type: Documentation
  url: https://zaklad.app/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://zaklad.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://zaklad.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zaklad.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zaklad.app/privacy
coverage:
  checked: '2026-11-29'
  detail: Documentation is available but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract could be found.
  evidence:
  - status: 200
    url: https://zaklad.app/docs/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-29'
description: 'zaklad-app is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://zaklad.app/og-default.png
layout: provider
modified: '2026-11-29'
name: zaklad
nav: Providers
network: true
overview: 'zaklad is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Design Systems, Figma, React, React Native, and Artificial Intelligence.


  zaklad''s developer surface includes documentation, pricing, engineering blog, and 9 more developer resources.'
plans:
- name: zaklad Plans Pricing
  plan_count: 4
  slug: zaklad-app-plans-pricing
random_paper: 37
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.57
      facet: regulatory
      mean: 18.4
      score: 7.9
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.51
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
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
  previous_composite: 16.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: zaklad Domain Security
  slug: zaklad-app-domain-security
  summary_line: TLSv1.3
slug: zaklad-app
tags:
- Design Systems
- Figma
- React
- React Native
- Artificial Intelligence
- Component Library
- Design Tools
website: https://zaklad.app/
---
