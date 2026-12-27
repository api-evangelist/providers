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
  href: https://artifacts.apis.io/helixintel/plans/helixintel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/helixintel-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/helixintel/hosts/helixintel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helixintel-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://helixintel.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://helixintel.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HelixIntel
- group: auth
  href: https://artifacts.apis.io/helixintel/security/helixintel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helixintel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://helixintel.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://helixintel.com/get-started/
- group: operate
  title: ''
  type: Support
  url: https://helixintel.com/support/
- group: company
  title: ''
  type: Blog
  url: https://helixintel.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://helixintel.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://helixintel.com/privacy-policy/
coverage:
  checked: '2026-12-03'
  detail: OpenAPI endpoint returns a login page, indicating authentication is required for API access.
  evidence:
  - status: 200
    url: https://app.helixintel.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-03'
description: HelixIntel is a Buffalo, NY‑based technology company that provides a property‑operations platform for maintenance teams and insurance partners. Their HelixCMMS product simplifies asset management, work order tracking, and preventive maintenance, while HelixPrevent offers insurers visibility into maintenance activities to reduce risk. Backed by Munich Re, HSB, and National Grid Partners, HelixIntel delivers practical, data‑driven solutions for real‑world challenges in facilities management and risk mitigation.
image: https://helixintel.com/wp-content/uploads/2024/09/Icons-Blue.png
layout: provider
modified: '2026-12-03'
name: HELIXintel
nav: Providers
network: true
overview: 'HELIXintel is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maintenance, Insurance, Property Ops, and Software-as-a-Service.


  HELIXintel''s developer surface includes pricing, getting-started guide, support, engineering blog, and 8 more developer resources.'
plans:
- name: HELIXintel Plans Pricing
  plan_count: 3
  slug: helixintel-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 19.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.38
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
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/helixintel/helixintel-2026-12-08T214239.png
security:
- kind: domain-security
  name: HELIXintel Domain Security
  slug: helixintel-domain-security
  summary_line: TLSv1.2 · DMARC
slug: helixintel
tags:
- Company
- Maintenance
- Insurance
- Property Ops
- Software-as-a-Service
website: https://helixintel.com/
---
