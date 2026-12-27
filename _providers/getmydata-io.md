---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
    agent_skills: documented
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
  score: 4.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, no credentials) through which an agent submits a public-web-data request, verifies the requester email, reviews a free preview, requests a fixed quote, hands the pe
  name: GetMyData MCP Server
  slug: getmydata-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/getmydata-io/plans/getmydata-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getmydata-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/getmydata-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/getmydata-io/changelog/getmydata-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getmydata-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/getmydata-io/getmydata-agent/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/getmydata-io/security/getmydata-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getmydata-io-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/getmydata-io/hosts/getmydata-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getmydata-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/getmydata-io/security/getmydata-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getmydata-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getmydata.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getmydata-io
created: '2026-12-25'
description: GetMyData collects public web data on request and returns it as rows (JSON, CSV or Excel with a field dictionary) for AI agents and people. An agent submits the sources, fields and row count through the GetMyData remote MCP server, the requester confirms an email one-time code, receives a free preview, and can then accept a fixed quote and pay on the GetMyData site before downloading the delivered files. Public data only; no logins or credentials are collected.
layout: provider
mcp_servers:
- description: Remote MCP server at getmydata.io over streamable HTTP; 15 tools listed.
  name: GetMyData MCP Server
  slug: io-getmydata-getmydata
modified: '2026-12-25'
name: GetMyData
nav: Providers
network: true
overview: 'GetMyData is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Web Data, Web Scraping, Data Extraction, and MCP.


  GetMyData''s developer surface includes changelog and 8 more developer resources.'
plans:
- name: GetMyData Plans Pricing
  plan_count: 2
  slug: getmydata-io-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 15.1
      score: 11.1
      weight: 0.15
    base: 16.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 65.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: GetMyData Domain Security
  slug: getmydata-io-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: GetMyData Vulnerability Disclosure
  slug: getmydata-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: getmydata
  slug: getmydata-io-getmydata
  url: https://artifacts.apis.io/getmydata-io/skills/getmydata-io-getmydata.md
slug: getmydata-io
tags:
- Company
- Web Data
- Web Scraping
- Data Extraction
- MCP
- AI Agents
- Datasets
website: https://getmydata.io/
---
