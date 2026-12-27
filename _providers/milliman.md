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
api_count: 0
artifact_total: 2
common:
- group: start
  title: ''
  type: SignUp
  url: https://www.milliman.com/en/insight/registered-index-linked-annuity-cap-setting-methodologies
- group: commercial
  title: ''
  type: Pricing
  url: https://www.milliman.com/en/Services/Predictive-analytics-solutions/Pricing-and-underwriting
- group: company
  title: ''
  type: Newsroom
  url: https://media.milliman.com/v1/media/edge/images/millimaninc5660-milliman6442-prod27d5-0001/media/Social-impact/Milliman-Impact-Report.pdf
- group: auth
  title: ''
  type: Compliance
  url: https://trust.milliman.com/
- group: other
  href: https://artifacts.apis.io/milliman/hosts/milliman-hosts.yml
  title: ''
  type: Hosts
  url: hosts/milliman-hosts.yml
- group: other
  href: https://artifacts.apis.io/milliman/vendors/milliman-vendors.yml
  title: ''
  type: Vendors
  url: vendors/milliman-vendors.yml
- group: auth
  href: https://artifacts.apis.io/milliman/security/milliman-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/milliman-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/milliman/security/milliman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/milliman-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://milliman.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://us.milliman.com/en/Terms-of-Use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.milliman.com/en/Privacy-Policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/milliman
coverage:
  checked: '2026-11-24'
  detail: Milliman is an actuarial consulting firm whose JavaScript-rendered sites (milliman.com, us.milliman.com) list software products but publish no developer portal, API docs, llms.txt or contract; api.milliman.com does not resolve and the only MCP-shaped path answered 403.
  evidence:
  - status: 200
    url: https://milliman.com/
  - status: 404
    url: https://milliman.com/llms.txt
  - status: 403
    url: https://milliman.com/api/mcp
  reason: no-developer-program
  state: none
created: '2026-11-24'
description: Milliman, Inc. is a global actuarial, risk management and technology consulting firm serving health, insurance, retirement and benefits, and risk clients through offices worldwide, with software products under Milliman Health Technology and Milliman Insurance Technology. No public developer program, API documentation or machine-readable contract was found.
image: https://assets.milliman.com/downloads/Millimanillustration090generalbusiness.jpg
layout: provider
modified: '2026-11-24'
name: Milliman
nav: Providers
network: true
overview: 'Milliman is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Actuarial, Insurance, Health, and Retirement.


  Milliman''s developer surface includes signup flow, pricing, and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 14.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.11
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Milliman Domain Security
  slug: milliman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Milliman Trust Center
  slug: milliman-trust-center
  summary_line: SOC 2
slug: milliman
tags:
- Company
- Actuarial
- Insurance
- Health
- Retirement
- Risk Management
- Consulting
website: https://milliman.com/
---
