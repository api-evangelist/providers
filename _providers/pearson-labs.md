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
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ONLYOFFICE
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pearsonlabs.ai/
- group: design
  href: https://artifacts.apis.io/pearson-labs/lifecycle/pearson-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pearson-labs-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/pearson-labs/hosts/pearson-labs-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pearson-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/pearson-labs/vendors/pearson-labs-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/pearson-labs-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pearsonlabs.ai/
- group: company
  title: ''
  type: Website
  url: https://www.pearsonlabs.ai/
- group: start
  title: ''
  type: Login
  url: https://app.pearsonlabs.ai/
- group: auth
  href: https://artifacts.apis.io/pearson-labs/security/pearson-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pearson-labs-domain-security.yml
coverage:
  checked: '2026-12-23'
  detail: Pearson's site is a stealth landing page with a request-access form, its product at app.pearsonlabs.ai is a Clerk login, api.pearsonlabs.ai serves 404/403 for discovery paths, and docs.pearsonlabs.ai is only a stock ONLYOFFICE Docs Developer Edition install page, so no public API or developer program exists.
  evidence:
  - status: 200
    url: https://www.pearsonlabs.ai/
  - status: 200
    url: https://app.pearsonlabs.ai/
  - status: 200
    url: https://docs.pearsonlabs.ai/welcome/
  - status: 404
    url: https://api.pearsonlabs.ai/openapi.json
  - status: 404
    url: https://www.pearsonlabs.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Pearson Labs (branded Pearson, pearsonlabs.ai) is a Y Combinator-backed startup building AI for companies and law firms to execute legal corporate transactions. Its product centres on Donna, described as a full AI associate built with agentic research and a self-healing agent harness, aimed at closing deals faster with smaller teams. The product is a login-gated web application at app.pearsonlabs.ai with an embedded ONLYOFFICE document editor; the company publishes no public API, developer documentation or SDKs.
layout: provider
modified: '2026-12-23'
name: Pearson Labs
nav: Providers
network: true
overview: 'Pearson Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Artificial Intelligence, and AI Agents.


  Pearson Labs'' developer surface includes documentation and 8 more developer resources.'
random_paper: 23
score:
  band: minimal
  composite: 9.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 10.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.11
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 44.6
    operational_transparency: 19.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Pearson Labs Domain Security
  slug: pearson-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pearson-labs
tags:
- Company
- Legal
- Legal Tech
- Artificial Intelligence
- AI Agents
- Corporate Transactions
website: https://www.pearsonlabs.ai/
---
