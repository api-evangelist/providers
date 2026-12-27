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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/saltbox/plans/saltbox-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saltbox-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/saltbox/llms/saltbox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/saltbox-llms.txt
- group: auth
  href: https://artifacts.apis.io/saltbox/well-known/saltbox-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/saltbox-help-security.txt
- group: agent
  href: https://artifacts.apis.io/saltbox/well-known/saltbox-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/saltbox-well-known.yml
- group: other
  href: https://artifacts.apis.io/saltbox/hosts/saltbox-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/saltbox-hosts.yml
- group: other
  href: https://artifacts.apis.io/saltbox/vendors/saltbox-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/saltbox-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saltbox.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.saltbox.com/en/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saltbox.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.saltbox.com/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.saltbox.com/resources/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.saltbox.com/blog/live-shopping
- group: start
  title: ''
  type: GettingStarted
  url: https://help.saltbox.com/en/articles/9627936-what-is-the-onboarding-process
- group: docs
  title: ''
  type: Documentation
  url: https://help.saltbox.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Saltbox
- group: auth
  href: https://artifacts.apis.io/saltbox/security/saltbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saltbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.saltbox.com/
coverage:
  checked: '2026-12-21'
  detail: No OpenAPI or other machine-readable contract discovered at the API host.
  evidence:
  - status: error
    url: https://api.saltbox.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Saltbox provides flexible warehouse, office, and fulfillment space solutions for ecommerce businesses across the United States. It offers on‑demand storage, shipping, and operational support, helping brands scale from startup to enterprise without long‑term leases. The platform includes community spaces, logistics services, and a member portal for managing inventory, orders, and workspace bookings.
image: https://cdn.prod.website-files.com/667d148040fe70ed2317d980/69763c7c966bbbc129013c4c_saltbox_select_image.webp
layout: provider
modified: '2026-12-20'
name: Saltbox
nav: Providers
network: true
overview: 'Saltbox is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Warehouse, E-Commerce, and Software-as-a-Service.


  Saltbox''s developer surface includes support, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Saltbox Plans Pricing
  plan_count: 3
  slug: saltbox-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 24.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.46
  coverage:
    artifact_dirs: 9
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Saltbox Domain Security
  slug: saltbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saltbox
tags:
- Company
- Logistics
- Warehouse
- E-Commerce
- Software-as-a-Service
website: https://www.saltbox.com/
---
