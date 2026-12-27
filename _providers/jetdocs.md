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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/jetdocs/plans/jetdocs-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jetdocs-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/jetdocs/hosts/jetdocs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jetdocs-hosts.yml
- group: other
  href: https://artifacts.apis.io/jetdocs/vendors/jetdocs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jetdocs-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jetdocs.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jetdocs.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://jetdocs.io/pricing
- group: auth
  href: https://artifacts.apis.io/jetdocs/security/jetdocs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jetdocs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jetdocs.io
coverage:
  checked: '2026-12-17'
  detail: The provider's API page redirects to a login portal with no publicly accessible OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.jetdocs.com/api
  reason: partner-login
  state: gated
created: '2026-12-17'
description: Jetdocs provides a universal ticketing infrastructure that powers internal request workflows across government, enterprise, and various industries. The platform enables teams to create, track, and resolve tickets efficiently, integrating with existing tools and offering APIs for automation and customization. Backed by Y Combinator, Jetdocs aims to streamline internal operations with a robust, scalable solution.
image: https://50bis8x3kzjxfitf.public.blob.vercel-storage.com/Featured%20Image/featured_image_jetdocs.jpg
layout: provider
modified: '2026-12-17'
name: Jetdocs
nav: Providers
network: true
overview: 'Jetdocs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Ticketing, Internal Operations, Workflow Automation, AI Assistant, and Integration.


  Jetdocs'' developer surface includes pricing and 7 more developer resources.'
plans:
- name: Jetdocs Plans Pricing
  plan_count: 1
  slug: jetdocs-plans-pricing
random_paper: 28
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.94
      facet: regulatory
      mean: 17.9
      score: 11.6
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Jetdocs Domain Security
  slug: jetdocs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jetdocs
tags:
- Ticketing
- Internal Operations
- Workflow Automation
- AI Assistant
- Integration
website: https://jetdocs.io
---
