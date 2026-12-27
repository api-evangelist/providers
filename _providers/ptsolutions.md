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
- description: Public API reference for PT Solutions services (currently undocumented with machine‑readable specs).
  name: PT Solutions API
  slug: pt-solutions-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/ptsolutions/hosts/ptsolutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ptsolutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/ptsolutions/vendors/ptsolutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ptsolutions-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ptsolutions.com/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://help.ptsolutions.com/support/home?logged_out=true
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ptsolutions.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://ptsolutions.com/resources/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.ptsolutions.com/
- group: auth
  href: https://artifacts.apis.io/ptsolutions/security/ptsolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ptsolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ptsolutions.com
coverage:
  checked: '2026-12-14'
  detail: Provider documentation is served via a JavaScript-rendered support portal without machine‑readable specs.
  evidence:
  - status: 200
    url: https://help.ptsolutions.com/support/home?logged_out=true
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: PT Solutions Physical Therapy is a healthcare provider offering comprehensive physical therapy services across multiple locations. They specialize in orthopedic, neurological, pediatric, and sports rehabilitation, providing treatments such as dry needling, concussion care, and post-surgical therapy. The company partners with health systems and private practices to improve patient access and care coordination, emphasizing evidence‑based recovery and personalized treatment plans.
layout: provider
modified: '2026-12-14'
name: PT Solutions Physical Therapy
nav: Providers
network: true
overview: 'PT Solutions Physical Therapy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Physical Therapy, Healthcare, Rehabilitation, Orthopedic, and Neurological.


  PT Solutions Physical Therapy''s developer surface includes support, engineering blog, documentation, and 6 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 12.1
      score: 7.1
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PT Solutions Physical Therapy Domain Security
  slug: ptsolutions-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ptsolutions
tags:
- Physical Therapy
- Healthcare
- Rehabilitation
- Orthopedic
- Neurological
website: https://ptsolutions.com
---
