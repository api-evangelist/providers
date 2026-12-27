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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for SEC-sourced income statements, balance sheets, cash flow, and 231 financial metrics across 21,577 stocks. LLM-ready with XBRL citations on every value.
  name: Financial API
  slug: financial-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/wisesheets-io/llms/wisesheets-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wisesheets-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/wisesheets-io/well-known/wisesheets-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wisesheets-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/wisesheets-io/hosts/wisesheets-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wisesheets-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/wisesheets-io/vendors/wisesheets-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wisesheets-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wisesheets.io/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://www.wisesheets.io/api/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wisesheets.io/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.wisesheets.io/api/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Wisesheets
- group: auth
  href: https://artifacts.apis.io/wisesheets-io/security/wisesheets-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wisesheets-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wisesheets.io/
coverage:
  detail: Documentation pages are HTML shells requiring JavaScript to view full API details.
  evidence:
  - status: 200
    url: https://www.wisesheets.io/api/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Wisesheets provides standardized, affordable financial data at scale for investors, developers, and AI agents. Their platform offers spreadsheet integration, an API, AI connectors, and SQL access, enabling users to incorporate reliable market data into applications, analyses, and automated workflows.
image: https://www.wisesheets.io/logo.png
layout: provider
modified: '2026-11-28'
name: Wisesheets
nav: Providers
network: true
overview: 'Wisesheets is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Data, and Artificial Intelligence.


  Wisesheets'' developer surface includes signup flow, documentation, and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 13.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Wisesheets Domain Security
  slug: wisesheets-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wisesheets-io
tags:
- Company
- Finance
- Data
- Artificial Intelligence
website: https://wisesheets.io/
---
