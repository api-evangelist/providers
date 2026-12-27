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
- group: commercial
  href: https://artifacts.apis.io/baseledgerip-com/plans/baseledgerip-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/baseledgerip-com-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/baseledgerip-com/hosts/baseledgerip-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baseledgerip-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/baseledgerip-com/vendors/baseledgerip-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/baseledgerip-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://baseledgerip.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baseledgerip.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://baseledgerip.com/Pricing
- group: auth
  href: https://artifacts.apis.io/baseledgerip-com/security/baseledgerip-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baseledgerip-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baseledgerip.com/
- group: commercial
  href: https://artifacts.apis.io/baseledgerip-com/terms/baseledgerip-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/baseledgerip-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/baseledgerip-com/privacy/baseledgerip-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/baseledgerip-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/baseledgerip-com/eligibility/baseledgerip-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/baseledgerip-com-eligibility.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://baseledgerip.com/
  reason: no-developer-program
  state: none
created: '2026-11-02'
description: BaseLedger IP provides AI-powered phone answering services for HVAC, plumbing, and electrical shops. Based in Virginia, the company offers a free trial with AI minutes, customizable pricing, and a focus on real‑world testing. It aims to reduce missed calls and lost jobs by handling inbound calls, qualifying leads, and integrating with shop pricing and service areas. The founder, Brooks Rembert, is a retired Army veteran with AI experience at a Fortune 100 firm.
image: https://baseledgerip.com/assets/og-image.png
layout: provider
modified: '2026-11-02'
name: BaseLedger IP
nav: Providers
network: true
overview: 'BaseLedger IP is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Phone Answering, HVAC, Plumbing, and Electrical.


  BaseLedger IP''s developer surface includes pricing and 10 more developer resources.'
plans:
- name: BaseLedger IP Plans Pricing
  plan_count: 2
  slug: baseledgerip-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: BaseLedger IP Rate Limits
  slug: baseledgerip-com-rate-limits
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.55
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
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
  previous_composite: 14.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BaseLedger IP Domain Security
  slug: baseledgerip-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baseledgerip-com
tags:
- Artificial Intelligence
- Phone Answering
- HVAC
- Plumbing
- Electrical
- Virginia
website: https://baseledgerip.com/
---
