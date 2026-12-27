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
    mcp_registry_listing: hosted
    mcp_server: documented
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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Open data and research datasets provided by Major Labs, accessible via their public data pages.
  name: Major Labs Data API
  slug: major-labs-data-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/majorlabs-co/llms/majorlabs-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/majorlabs-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/majorlabs-co/mcp/majorlabs-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/majorlabs-co-mcp.yml
- group: auth
  href: https://artifacts.apis.io/majorlabs-co/well-known/majorlabs-co-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/majorlabs-co-security.txt
- group: agent
  href: https://artifacts.apis.io/majorlabs-co/well-known/majorlabs-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/majorlabs-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/majorlabs-co/hosts/majorlabs-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/majorlabs-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/majorlabs-co/vendors/majorlabs-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/majorlabs-co-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://majorlabs.co/trust
- group: auth
  title: ''
  type: Security
  url: https://majorlabs.co/security
- group: auth
  href: https://artifacts.apis.io/majorlabs-co/security/majorlabs-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/majorlabs-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/majorlabs-co/security/majorlabs-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/majorlabs-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://majorlabs.co/
- group: docs
  title: ''
  type: Documentation
  url: https://majorlabs.co/data
- group: docs
  title: ''
  type: APIReference
  url: https://majorlabs.co/tools
- group: company
  title: ''
  type: Blog
  url: https://majorlabs.co/essays
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/major-matters
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://majorlabs.co/privacy
coverage:
  checked: '2026-11-17'
  detail: Data pages are large HTML with no machine‑readable OpenAPI spec; only human‑readable datasets are listed.
  evidence:
  - status: 200
    url: https://majorlabs.co/data
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Major Labs is an independent, non‑commercial research studio focused on measuring the agentic web. Founded by payments product leader Charlie Major, it publishes open data, tools, essays and longitudinal studies on AI agents, payment protocols, and security. The site offers datasets, research reports, and a suite of open‑source tools for the MCP ecosystem, aiming to provide transparent metrics and insights for developers and policymakers.
image: https://majorlabs.co/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at majorlabs.co.
  name: Major Labs MCP Server
  slug: majorlabs-co-mcp-yml
modified: '2026-11-17'
name: Major Labs
nav: Providers
network: true
overview: 'Major Labs is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Research, Data, Artificial Intelligence, Payments, and Open Source.


  Major Labs'' developer surface includes documentation, API reference, engineering blog, and 13 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.13
      facet: regulatory
      mean: 19.5
      score: 18.6
      weight: 0.15
    base: 16.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.09
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 76.7
    operational_transparency: 14.3
  previous_composite: 16.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/majorlabs-co/majorlabs-co-2026-12-08T225830.png
security:
- kind: domain-security
  name: Major Labs Domain Security
  slug: majorlabs-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Major Labs Vulnerability Disclosure
  slug: majorlabs-co-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: majorlabs-co
tags:
- Research
- Data
- Artificial Intelligence
- Payments
- Open Source
website: https://majorlabs.co/
---
