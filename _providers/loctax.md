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
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.loctax.com
- group: start
  title: ''
  type: SignUp
  url: https://www.loctax.com/trial
- group: company
  title: ''
  type: Blog
  url: https://www.loctax.com/resources
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.loctax.com
- group: auth
  title: ''
  type: Compliance
  url: https://trust.loctax.com
- group: auth
  href: https://artifacts.apis.io/loctax/security/loctax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loctax-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/loctax
- group: other
  href: https://artifacts.apis.io/loctax/compliance/loctax-compliance.yml
  title: ''
  type: Attestations
  url: compliance/loctax-compliance.yml
created: '2026-07-17'
description: Loctax is a collaborative tax compliance, risk, and governance platform built for global in-house tax teams. Founded in 2020 and based in Gent, Belgium, its Global Tax Intelligence Platform lets teams ask any tax question grounded in their own company data and IBFD's authoritative tax content spanning 220+ jurisdictions, then act on the answer with workflow, compliance-monitoring, risk, and controversy-management tooling. Loctax is backed by Index Ventures, Cavalry Ventures, and Seedcamp, and in 2026 was acquired by Tax Systems to build a combined EMEA tax-technology platform. Loctax is a closed enterprise SaaS product with no public developer API, portal, or specification at the time of this profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/loctax.png
layout: provider
modified: '2026-07-20'
name: Loctax
nav: Providers
network: true
overview: 'Loctax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tax, Tax Compliance, Governance, and Risk Management.


  Loctax''s developer surface includes signup flow, engineering blog, and 6 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.84
      facet: regulatory
      mean: 15.1
      score: 9.5
      weight: 0.15
    base: 11.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
    - global
  previous_composite: 10.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loctax/loctax-2026-07-25T225443.png
security:
- kind: domain-security
  name: Loctax Domain Security
  slug: loctax-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Loctax Trust Center
  slug: loctax-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
slug: loctax
tags:
- Company
- Tax
- Tax Compliance
- Governance
- Risk Management
- Legal Tech
- Software-as-a-Service
- Fintech
- Artificial Intelligence
- Platform
- Global
- Compliance
website: https://www.loctax.com
---
