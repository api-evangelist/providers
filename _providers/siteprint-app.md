---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Siteprint provides an API for extracting design elements from websites, as described in its documentation.
  name: Siteprint API
  slug: siteprint-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/siteprint-app/plans/siteprint-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/siteprint-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/siteprint-app/llms/siteprint-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/siteprint-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/siteprint-app/well-known/siteprint-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/siteprint-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/siteprint-app/hosts/siteprint-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/siteprint-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/siteprint-app/vendors/siteprint-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/siteprint-app-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://siteprint.app/support
- group: auth
  href: https://artifacts.apis.io/siteprint-app/security/siteprint-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/siteprint-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://siteprint.app/
- group: company
  title: ''
  type: Blog
  url: https://siteprint.app/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://siteprint.app/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://siteprint.app/privacy
coverage:
  detail: 'No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found despite documentation pages. evidence: - url: https://siteprint.app/openapi.json status: 404 - url: https://siteprint.app/api status: 404 checked: 2026-11-25'
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Siteprint provides a web-based tool that extracts design elements such as colors, fonts, spacing, and assets from any website URL. Users can generate design prompts, create design documentation, and compare site designs. The service offers both free and paid plans, with features like AI‑generated design suggestions, a Safari extension, and the ability to mix multiple sites into a single design.
image: https://siteprint.app/assets/social-card.png?v=1794054224
layout: provider
modified: '2026-11-25'
name: Siteprint
nav: Providers
network: true
overview: 'Siteprint is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Design, Artificial Intelligence, Software-as-a-Service, and Web Tool.


  Siteprint''s developer surface includes support, engineering blog, pricing, and 8 more developer resources.'
plans:
- name: Siteprint Plans Pricing
  plan_count: 1
  slug: siteprint-app-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 15.1
      score: 5.5
      weight: 0.15
    base: 15.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.26
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Siteprint Domain Security
  slug: siteprint-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: siteprint-app
tags:
- Company
- Design
- Artificial Intelligence
- Software-as-a-Service
- Web Tool
website: https://siteprint.app/
---
