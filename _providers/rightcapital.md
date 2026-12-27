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
- description: API for RightCapital financial planning platform
  name: RightCapital API
  slug: rightcapital-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/rightcapital/well-known/rightcapital-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rightcapital-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/rightcapital/plans/rightcapital-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rightcapital-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.rightcapital.com/
- group: other
  href: https://artifacts.apis.io/rightcapital/hosts/rightcapital-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rightcapital-hosts.yml
- group: other
  href: https://artifacts.apis.io/rightcapital/vendors/rightcapital-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rightcapital-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rightcapital.com/legal/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.rightcapital.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rightcapital.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rightcapital.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.rightcapital.com/news/
- group: start
  title: ''
  type: Login
  url: https://app.rightcapital.com/account/login
- group: company
  title: ''
  type: Blog
  url: https://www.rightcapital.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.rightcapital.com/getting-started/setting-up-your-account
- group: docs
  title: ''
  type: Documentation
  url: https://help.rightcapital.com/
- group: auth
  href: https://artifacts.apis.io/rightcapital/security/rightcapital-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rightcapital-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rightcapital/security/rightcapital-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rightcapital-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/rightcapital/security/rightcapital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rightcapital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rightcapital.com/
created: '2026-12-20'
description: RightCapital provides cloud‑based financial planning software designed for independent financial advisors and wealth management firms. The platform offers interactive retirement planning, tax‑efficient strategy modeling, risk tolerance assessment, and client collaboration tools. Advisors can create personalized plan snapshots, share them securely via a client portal, and integrate tax return data to optimize recommendations. RightCapital emphasizes intuitive user experience, scalability for growing practices, and compliance‑focused features such as secure data handling and detailed reporting.
image: https://www.rightcapital.com/og/home/?v=efecbca1
layout: provider
modified: '2026-12-20'
name: RightCapital
nav: Providers
network: true
overview: 'RightCapital is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Financial Planning, Wealth Management, Advisor-Tools, and Software-as-a-Service.


  RightCapital''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
plans:
- name: RightCapital Plans Pricing
  plan_count: 4
  slug: rightcapital-plans-pricing
random_paper: 36
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 26.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.56
  coverage:
    artifact_dirs: 8
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 9.5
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
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RightCapital Domain Security
  slug: rightcapital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RightCapital Vulnerability Disclosure
  slug: rightcapital-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: RightCapital Trust Center
  slug: rightcapital-trust-center
  summary_line: SOC 2, PCI DSS
slug: rightcapital
tags:
- Finance
- Financial Planning
- Wealth Management
- Advisor-Tools
- Software-as-a-Service
website: https://www.rightcapital.com/
---
