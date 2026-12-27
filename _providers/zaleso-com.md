---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  href: https://artifacts.apis.io/zaleso-com/plans/zaleso-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zaleso-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zaleso-com/hosts/zaleso-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zaleso-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/zaleso-com/vendors/zaleso-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zaleso-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zaleso-com/security/zaleso-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zaleso-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zaleso.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://zaleso.com/developer/
- group: docs
  title: ''
  type: Documentation
  url: https://zaleso.com/developer/
- group: docs
  title: ''
  type: APIReference
  url: https://zaleso.com/developer/
- group: start
  title: ''
  type: GettingStarted
  url: https://zaleso.com/about/
- group: operate
  title: ''
  type: Support
  url: https://zaleso.com/contact/
- group: commercial
  title: ''
  type: Pricing
  url: https://zaleso.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zaleso.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zaleso.com/privacy/
coverage:
  checked: '2026-11-29'
  detail: Zaleso provides client‑side tools that run entirely in the browser with no server‑side API.
  evidence:
  - status: 200
    url: https://zaleso.com
  reason: not-a-software-company
  state: none
created: '2026-11-29'
description: Zaleso provides fast, free, client‑side business paperwork tools for small businesses. Its suite includes invoice generation, tax calculators, PDF and image utilities, and quick conversion tools, all running entirely in the user’s browser with no uploads or server‑side processing. The platform is operated by Kodah Labs Limited in Nigeria and offers a privacy‑first approach, ensuring user data never leaves the device. Zaleso also offers a paid Pro tier with higher limits and sync features.
image: https://zaleso.com/og/default.png
layout: provider
modified: '2026-11-29'
name: Zaleso
nav: Providers
network: true
overview: 'Zaleso is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Tools, Invoicing, Tax, and PDF.


  Zaleso''s developer surface includes documentation, API reference, getting-started guide, support, pricing, and 8 more developer resources.'
plans:
- name: Zaleso Plans Pricing
  plan_count: 3
  slug: zaleso-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 23.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.6
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 41.9
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zaleso Domain Security
  slug: zaleso-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zaleso-com
tags:
- Business
- Tools
- Invoicing
- Tax
- PDF
website: https://zaleso.com/
---
