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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for PredictLeads data access
  name: PredictLeads API
  slug: predictleads-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://predictleads.com/security
- group: agent
  href: https://artifacts.apis.io/predictleads-com/llms/predictleads-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/predictleads-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/predictleads-com/well-known/predictleads-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/predictleads-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/predictleads-com/hosts/predictleads-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/predictleads-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/predictleads-com/packages/predictleads-com-packages.yml
  title: ''
  type: SDKs
  url: packages/predictleads-com-packages.yml
- group: build
  href: https://artifacts.apis.io/predictleads-com/packages/predictleads-com-packages.yml
  title: ''
  type: Packages
  url: packages/predictleads-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://predictleads.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PredictLeads
- group: auth
  href: https://artifacts.apis.io/predictleads-com/security/predictleads-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/predictleads-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/predictleads-com/security/predictleads-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/predictleads-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://predictleads.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.predictleads.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.predictleads.com/api_endpoints
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.predictleads.com/guide/getting_started
- group: commercial
  title: ''
  type: Pricing
  url: https://predictleads.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://predictleads.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://predictleads.com/terms_and_conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://predictleads.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.predictleads.com
coverage:
  checked: '2026-11-21'
  detail: Documentation is rendered HTML with no machine‑readable OpenAPI/AsyncAPI/GraphQL spec discovered.
  evidence:
  - status: 200
    url: https://docs.predictleads.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: PredictLeads provides company intelligence data built for AI applications. Their mission is to create datasets indicative of company performance, offering detailed insights, news events, job openings, technologies, and key customers. They aim to add value for partners through high‑quality, long‑term curated data, supporting sales enablement, market analysis, and strategic decision‑making.
image: https://predictleads.com/vite/assets/predictleads-og-BH9OKJct.png
layout: provider
modified: '2026-11-21'
name: PredictLeads
nav: Providers
network: true
overview: 'PredictLeads is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company Intelligence, B2B Data, Technographics, Financing Events, and API Data Services.


  PredictLeads'' developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, and 14 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 21.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 19.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PredictLeads Domain Security
  slug: predictleads-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: PredictLeads Trust Center
  slug: predictleads-com-trust-center
  summary_line: SOC 2
slug: predictleads-com
tags:
- Company Intelligence
- B2B Data
- Technographics
- Financing Events
- API Data Services
- Market Intelligence
website: https://predictleads.com/
---
