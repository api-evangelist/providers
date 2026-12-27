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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/outpave/llms/outpave-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outpave-llms.txt
- group: auth
  href: https://artifacts.apis.io/outpave/well-known/outpave-developers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/outpave-developers-security.txt
- group: agent
  href: https://artifacts.apis.io/outpave/well-known/outpave-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outpave-well-known.yml
- group: other
  href: https://artifacts.apis.io/outpave/hosts/outpave-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outpave-hosts.yml
- group: other
  href: https://artifacts.apis.io/outpave/vendors/outpave-vendors.yml
  title: ''
  type: Vendors
  url: vendors/outpave-vendors.yml
- group: build
  href: https://artifacts.apis.io/outpave/packages/outpave-packages.yml
  title: ''
  type: Packages
  url: packages/outpave-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outpave.com/legal/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://outpave.com/security
- group: build
  title: ''
  type: SDKs
  url: https://outpave.com/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outpave.com/legal/privacy-and-security
- group: company
  title: ''
  type: Newsroom
  url: https://outpave.com/news
- group: start
  title: ''
  type: Login
  url: https://login.outpave.com/oauth/account/login
- group: company
  title: ''
  type: Blog
  url: https://outpave.com/blog/card-program-operations
- group: start
  title: ''
  type: GettingStarted
  url: https://help.outpave.com/categories/973446-getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.outpave.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/outpave
- group: auth
  href: https://artifacts.apis.io/outpave/security/outpave-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outpave-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outpave.com/
coverage:
  checked: '2026-12-18'
  detail: The provider's main site returns a JavaScript shell with no machine-readable API documentation.
  evidence:
  - status: 200
    url: https://outpave.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Outpave provides card program operations and issuing software that can be accessed through a client’s own application, Outpave’s white‑label applications, or embedded SDK components. The platform offers APIs, administrative tools, dispute workflows, and ongoing maintenance for fintechs, banks, software companies, marketplaces and other platforms building card programs for their customers. Pricing, implementation and support details are defined in proposals and agreements.
image: https://outpave.com/opengraph-image
layout: provider
modified: '2026-12-18'
name: Outpave
nav: Providers
network: true
overview: 'Outpave is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Card Issuing, White‑label Applications, Embedded Finance, SDK, and Platform Operations.


  Outpave''s developer surface includes engineering blog, getting-started guide, documentation, and 15 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.22
      facet: regulatory
      mean: 19.5
      score: 21.0
      weight: 0.15
    base: 20.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.45
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 30.2
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Outpave Domain Security
  slug: outpave-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: outpave
tags:
- Card Issuing
- White‑label Applications
- Embedded Finance
- SDK
- Platform Operations
- Fintech
website: https://outpave.com/
---
