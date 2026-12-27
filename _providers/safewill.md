---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/safewill/plans/safewill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/safewill-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://safewill.com/security
- group: agent
  href: https://artifacts.apis.io/safewill/llms/safewill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safewill-llms.txt
- group: auth
  href: https://artifacts.apis.io/safewill/well-known/safewill-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/safewill-help-security.txt
- group: agent
  href: https://artifacts.apis.io/safewill/well-known/safewill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safewill-well-known.yml
- group: other
  href: https://artifacts.apis.io/safewill/hosts/safewill-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/safewill-hosts.yml
- group: other
  href: https://artifacts.apis.io/safewill/vendors/safewill-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/safewill-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://safewill.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.safewill.com/en/
- group: auth
  title: ''
  type: Security
  url: https://safewill.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://safewill.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://safewill.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.safewill.com/log-in
- group: company
  title: ''
  type: Blog
  url: https://safewill.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.safewill.com/
- group: auth
  href: https://artifacts.apis.io/safewill/security/safewill-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/safewill-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/safewill/security/safewill-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/safewill-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/safewill/security/safewill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safewill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://safewill.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://api.safewill.com/mcp
  - status: 200
    url: https://safewill.com
  - status: 403
    url: https://equityzen.com/company/safewill
  reason: no-developer-program
  state: none
created: '2026-12-18'
description: Safewill is an Australian‑New Zealand based online estate‑planning platform that enables individuals to create legally valid Wills and Power of Attorney documents quickly and affordably. The service guides users through a simple questionnaire, generates the required legal documents, and offers review by qualified lawyers. Safewill aims to make estate planning accessible without hidden fees, providing a digital, secure, and compliant solution for personal and family legacy planning.
image: https://safewill.com/opengraph.jpg
layout: provider
modified: '2026-12-18'
name: Safewill
nav: Providers
network: true
overview: 'Safewill is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Estate Planning, Will Writing, Australia, and New Zealand.


  Safewill''s developer surface includes support, pricing, engineering blog, documentation, and 15 more developer resources.'
plans:
- name: Safewill Plans Pricing
  plan_count: 2
  slug: safewill-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 26.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 24.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.18
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 66.1
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Safewill Domain Security
  slug: safewill-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Safewill Vulnerability Disclosure
  slug: safewill-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Safewill Trust Center
  slug: safewill-trust-center
  summary_line: ISO 27001, PCI DSS
slug: safewill
tags:
- Company
- Estate Planning
- Will Writing
- Australia
- New Zealand
website: https://safewill.com
---
