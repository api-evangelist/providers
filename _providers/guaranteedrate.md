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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/guaranteedrate/well-known/guaranteedrate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guaranteedrate-well-known.yml
- group: other
  href: https://artifacts.apis.io/guaranteedrate/hosts/guaranteedrate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guaranteedrate-hosts.yml
- group: other
  href: https://artifacts.apis.io/guaranteedrate/vendors/guaranteedrate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guaranteedrate-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rate.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.rate.com/sp
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rate.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.rate.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.rate.com/about-us/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://www.rate.com/rateconcierge
- group: auth
  href: https://artifacts.apis.io/guaranteedrate/security/guaranteedrate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guaranteedrate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rate.com
coverage:
  checked: '2026-12-03'
  detail: No public developer program or API documentation is available on the company's website.
  evidence:
  - status: 200
    url: https://www.rate.com
  reason: no-developer-program
  state: none
created: '2026-12-02'
description: Rate (formerly Guaranteedrate) is a leading mortgage lending platform in the United States, offering home purchase, refinance, and home equity loan solutions. The company provides a digital experience for borrowers, loan officers, and partners, integrating loan application, rate quotes, and loan management through its online portal and APIs. Rate focuses on transparent pricing, fast approvals, and a wide network of mortgage professionals to help customers achieve homeownership.
image: https://images-cs.rate.com/v3/assets/blt4bf507db5c9bc5ae/bltb56256f0e773405d/667f47affcee4a1afe2dfda6/RATE.png?format=jpg&width=1200&height=491&quality=80
layout: provider
modified: '2026-12-02'
name: Rate
nav: Providers
network: true
overview: 'Rate is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Lending, and Finance.


  Rate''s developer surface includes support, getting-started guide, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 10.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.13
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 42.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/guaranteedrate/guaranteedrate-2026-12-08T213531.png
security:
- kind: domain-security
  name: Rate Domain Security
  slug: guaranteedrate-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: guaranteedrate
tags:
- Company
- Mortgage
- Lending
- Finance
website: https://www.rate.com
---
