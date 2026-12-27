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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/stavvy/hosts/stavvy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stavvy-hosts.yml
- group: other
  href: https://artifacts.apis.io/stavvy/vendors/stavvy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stavvy-vendors.yml
- group: build
  href: https://artifacts.apis.io/stavvy/packages/stavvy-packages.yml
  title: ''
  type: SDKs
  url: packages/stavvy-packages.yml
- group: build
  href: https://artifacts.apis.io/stavvy/packages/stavvy-packages.yml
  title: ''
  type: Packages
  url: packages/stavvy-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.stavvy.com/
- group: operate
  title: ''
  type: Support
  url: https://help.stavvy.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.stavvy.com/docs/intro
- group: docs
  title: ''
  type: Documentation
  url: https://developer.stavvy.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stavvy
- group: auth
  href: https://artifacts.apis.io/stavvy/security/stavvy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stavvy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stavvy.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stavvy.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stavvy.com/terms-of-use
- group: company
  title: ''
  type: Blog
  url: https://blog.stavvy.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.stavvy.com
coverage:
  checked: '2026-12-18'
  detail: Developer docs are served as a Docusaurus JavaScript site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://developer.stavvy.com/docs/intro
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Stavvy provides a digital real‑estate transaction platform that streamlines mortgage lending, servicing, and home‑equity processes. Their cloud‑based solution enables lenders, servicers, and title companies to close loans faster, reduce manual paperwork, and improve compliance. The platform offers e‑closing, digital notarization, loan‑servicing workflows, and integration with existing banking systems, helping clients modernize mortgage operations and enhance borrower experiences.
layout: provider
modified: '2026-12-18'
name: Stavvy
nav: Providers
network: true
overview: 'Stavvy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Real Estate, Digital Platform, and Fintech.


  Stavvy''s developer surface includes support, getting-started guide, documentation, engineering blog, and 11 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 18.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.64
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 44.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stavvy Domain Security
  slug: stavvy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stavvy
tags:
- Company
- Mortgage
- Real Estate
- Digital Platform
- Fintech
website: https://stavvy.com
---
