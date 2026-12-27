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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/tractionag/plans/tractionag-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tractionag-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/tractionag/hosts/tractionag-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tractionag-hosts.yml
- group: other
  href: https://artifacts.apis.io/tractionag/vendors/tractionag-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tractionag-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.tractionag.com/company/trust-center
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tractionag.com/pricing-and-plans
- group: company
  title: ''
  type: Newsroom
  url: https://www.tractionag.com/media
- group: start
  title: ''
  type: Login
  url: https://www.tractionag.com/login
- group: company
  title: ''
  type: Blog
  url: https://www.tractionag.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tractionag.com/getting-started
- group: auth
  href: https://artifacts.apis.io/tractionag/security/tractionag-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tractionag-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tractionag.com
created: '2026-12-23'
description: Traction Ag provides cloud‑based farm accounting and management software that helps growers track finances, payroll, taxes, and field operations in one integrated platform. Founded in 2020 and based in Auburn, Indiana, the company serves independent farms and large‑scale operators, offering features such as profit‑center reporting, schedule F filing, vendor management, and real‑time cost analytics. Traction Ag emphasizes data ownership and privacy, holding an Ag Data Transparent certification, and integrates with popular ag‑tech services to streamline farm business workflows.
image: https://cdn.prod.website-files.com/6842a61b8c67691b34062aac/68e947fb0ae0573ea4d125b0_Traction%20-%20Home%20-%20Hero%20(2)-min.png
layout: provider
modified: '2026-12-23'
name: Tractionag
nav: Providers
network: true
overview: 'Tractionag is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Farm Management, Accounting Software, and Software-as-a-Service.


  Tractionag''s developer surface includes pricing, engineering blog, getting-started guide, and 8 more developer resources.'
plans:
- name: Tractionag Plans Pricing
  plan_count: 7
  slug: tractionag-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 15.1
      score: 8.0
      weight: 0.15
    base: 18.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.96
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 0.0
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
    score: 8.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tractionag Domain Security
  slug: tractionag-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tractionag
tags:
- Company
- Agriculture
- Farm Management
- Accounting Software
- Software-as-a-Service
website: https://www.tractionag.com
---
