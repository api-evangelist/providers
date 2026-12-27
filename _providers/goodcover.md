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
api_count: 1
apis:
- description: API endpoints are not publicly documented; no machine‑readable contract was found.
  name: Goodcover API
  slug: goodcover-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/goodcover/llms/goodcover-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/goodcover-llms.txt
- group: other
  href: https://artifacts.apis.io/goodcover/hosts/goodcover-hosts.yml
  title: ''
  type: Hosts
  url: hosts/goodcover-hosts.yml
- group: other
  href: https://artifacts.apis.io/goodcover/vendors/goodcover-vendors.yml
  title: ''
  type: Vendors
  url: vendors/goodcover-vendors.yml
- group: build
  href: https://artifacts.apis.io/goodcover/packages/goodcover-packages.yml
  title: ''
  type: SDKs
  url: packages/goodcover-packages.yml
- group: build
  href: https://artifacts.apis.io/goodcover/packages/goodcover-packages.yml
  title: ''
  type: Packages
  url: packages/goodcover-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.goodcover.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.goodcover.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.goodcover.com/press
- group: start
  title: ''
  type: Login
  url: https://app.goodcover.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.goodcover.com/guides
- group: company
  title: ''
  type: Blog
  url: https://www.goodcover.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/goodcover
- group: auth
  href: https://artifacts.apis.io/goodcover/security/goodcover-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/goodcover-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.goodcover.com/
coverage:
  detail: Guides page loads content via JavaScript, no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://www.goodcover.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Goodcover Insurance Solutions, LLC provides modern renters insurance. The company offers cooperative coverage options, guides, and comparison tools for renters. It operates an online platform with resources such as legal liability guides, state-specific information, and a blog. Goodcover is licensed to sell property‑casualty insurance products and partners with carriers for compensation.
image: https://www.goodcover.com/cdn-cgi/image/width=1200,format=jpeg/images/og-default.png
layout: provider
modified: '2026-12-02'
name: Goodcover
nav: Providers
network: true
overview: 'Goodcover is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Renters, Fintech, Insurance Tech, and Cooperative.


  Goodcover''s developer surface includes documentation, engineering blog, and 12 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 16.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.31
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/goodcover/goodcover-2026-12-08T212850.png
security:
- kind: domain-security
  name: Goodcover Domain Security
  slug: goodcover-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: goodcover
tags:
- Insurance
- Renters
- Fintech
- Insurance Tech
- Cooperative
- Company
website: https://www.goodcover.com/
---
