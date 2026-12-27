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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/qeemahcloud-com/llms/qeemahcloud-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qeemahcloud-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/qeemahcloud-com/well-known/qeemahcloud-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qeemahcloud-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/qeemahcloud-com/hosts/qeemahcloud-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qeemahcloud-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qeemahcloud-com/vendors/qeemahcloud-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qeemahcloud-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qeemahcloud-com/security/qeemahcloud-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qeemahcloud-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qeemahcloud.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://qeemahcloud.com/en/pricing/
- group: company
  title: ''
  type: Blog
  url: https://qeemahcloud.com/en/blog/
- group: operate
  title: ''
  type: Contact
  url: https://qeemahcloud.com/en/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qeemahcloud.com/en/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qeemahcloud.com/en/privacy/
coverage:
  checked: '2026-11-22'
  detail: No public developer documentation or API specification was found; attempts to fetch OpenAPI at https://api.qeemahcloud.com/openapi.json returned 404.
  evidence:
  - status: 404
    url: https://api.qeemahcloud.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-22'
description: Qeemah is a Saudi‑based cloud platform offering integrated accounting, inventory, point‑of‑sale, payroll and compliance solutions for SMEs. Founded to simplify financial management, it provides ZATCA Phase 2 e‑invoicing, multi‑warehouse inventory, and a modular ERP architecture with over 50 modules. The mission is to be the operating system for Saudi businesses, delivering real‑time control, local support, and compliance tools tailored to the Kingdom and UAE markets.
layout: provider
modified: '2026-11-22'
name: Qeemah
nav: Providers
network: true
overview: 'Qeemah is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Accounting, Software-as-a-Service, Saudi Arabia, ERP, and Cloud.


  Qeemah''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.08
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.1
  provenance:
    mcp: derived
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
  name: Qeemah Domain Security
  slug: qeemahcloud-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qeemahcloud-com
tags:
- Accounting
- Software-as-a-Service
- Saudi Arabia
- ERP
- Cloud
website: https://qeemahcloud.com/
---
