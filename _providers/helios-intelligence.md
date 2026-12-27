---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/helios-intelligence/hosts/helios-intelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/helios-intelligence-hosts.yml
- group: other
  href: https://artifacts.apis.io/helios-intelligence/vendors/helios-intelligence-vendors.yml
  title: ''
  type: Vendors
  url: vendors/helios-intelligence-vendors.yml
- group: auth
  href: https://artifacts.apis.io/helios-intelligence/security/helios-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/helios-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.heliosinc.ai/
- group: other
  title: ''
  type: Product
  url: https://www.myhelios.com/
- group: company
  title: ''
  type: About
  url: https://www.myhelios.com/about
- group: operate
  title: ''
  type: FAQ
  url: https://www.myhelios.com/faq
- group: company
  title: ''
  type: Careers
  url: https://www.heliosinc.ai/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.heliosinc.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/helios-intelligence
- group: other
  title: ''
  type: X
  url: https://x.com/heliosforyou
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/heliosforyou/
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/helios-intelligence
created: '2026-12-16'
description: 'Helios Intelligence (branded Helios, Y Combinator F26) is a Boston-based health technology company founded in 2025 that builds an at-home molecular blood test: a single drop of blood is read for a broad panel of biomarkers to estimate biological age, show how fast a person is aging and what health risks are coming, and suggest what to do about it. The consumer product is sold at myhelios.com (currently a waitlist for early access) and the corporate site is heliosinc.ai. The founders, Omar Abudayyeh and Jonathan Gootenberg, are Harvard researchers known for CRISPR-based diagnostics and proteomics work. The company is backed by Y Combinator and Formation VC. It publishes no public API, developer portal or developer documentation.'
image: https://www.myhelios.com/brand/og-helios-live-younger.jpg
layout: provider
modified: '2026-12-16'
name: Helios Intelligence
nav: Providers
network: true
overview: 'Helios Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Diagnostics, and Biomarkers.


  Helios Intelligence''s developer surface includes FAQ and 12 more developer resources.'
plans:
- name: Helios Intelligence Plans Pricing
  plan_count: 0
  slug: helios-intelligence-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Helios Intelligence Rate Limits
  slug: helios-intelligence-rate-limits
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 6.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Helios Intelligence Domain Security
  slug: helios-intelligence-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: helios-intelligence
tags:
- Company
- Health
- Healthcare
- Diagnostics
- Biomarkers
- Longevity
- Blood Testing
- Proteomics
website: https://www.heliosinc.ai/
---
