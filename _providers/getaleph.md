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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/getaleph/well-known/getaleph-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getaleph-well-known.yml
- group: other
  href: https://artifacts.apis.io/getaleph/hosts/getaleph-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getaleph-hosts.yml
- group: build
  href: https://artifacts.apis.io/getaleph/integrations/getaleph-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getaleph-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getaleph/vendors/getaleph-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getaleph-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.getaleph.com/platform/security
- group: company
  title: ''
  type: Website
  url: https://www.getaleph.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getaleph.com/
- group: company
  title: ''
  type: Blog
  url: https://www.getaleph.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.getaleph.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://www.getaleph.com/trial
- group: start
  title: ''
  type: Login
  url: https://app.getaleph.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getaleph
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getaleph.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getaleph.com/privacy-policy
- group: agent
  href: https://artifacts.apis.io/getaleph/mcp/getaleph-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getaleph-mcp.yml
- group: design
  href: https://artifacts.apis.io/getaleph/conformance/getaleph-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getaleph-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.getaleph.com/platform/ai/mcp
- group: auth
  href: https://artifacts.apis.io/getaleph/security/getaleph-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getaleph-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/getaleph/llms/getaleph-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getaleph-llms.txt
- group: commercial
  href: https://artifacts.apis.io/getaleph/terms/getaleph-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getaleph-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getaleph/privacy/getaleph-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getaleph-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/getaleph/data-license/getaleph-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getaleph-data-license.yml
coverage:
  detail: Documentation is public but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found despite probing all common spec URLs.
  evidence:
  - status: 404
    url: https://api.getaleph.com/openapi.json
  - status: 404
    url: https://api.getaleph.com/openapi.yaml
  - status: 404
    url: https://api.getaleph.com/swagger.json
  - status: 404
    url: https://api.getaleph.com/v1/openapi.json
  - status: 404
    url: https://api.getaleph.com/api-docs
  - status: 404
    url: https://api.getaleph.com/docs
  - status: 404
    url: https://api.getaleph.com/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-17'
description: Aleph (Getaleph) is an AI-native financial planning and analysis (FP&A) platform that automates finance busywork so teams can focus on strategic work. It consolidates data from 150+ ERP, CRM, and HRIS integrations using no-code tools, syncs live data into Excel and Google Sheets, and builds interactive dashboards for stakeholders. The Aleph Agent delivers instant, auditable answers in Slack, Teams, or Aleph, and the hosted Aleph Agent MCP server plugs governed financial data directly into Claude, ChatGPT, Cursor, and other MCP-compatible AI tools without CSV exports. Aleph is SOC 1 & 2 Type II certified and is backed by Khosla Ventures.
image: https://cdn.prod.website-files.com/6778d1207e03199a243dafef/67a195074ba210ec502ca6d5_aleph-sg.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.getaleph.com over HTTP.
  name: Aleph Agent MCP
  slug: aleph-agent-mcp
modified: '2026-07-19'
name: Getaleph
nav: Providers
network: true
overview: 'Getaleph is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, FP&A, Financial Planning, and Data Consolidation.


  Getaleph''s developer surface includes documentation, engineering blog, support, signup flow, and 18 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 22.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.09
      facet: regulatory
      mean: 15.1
      score: 29.0
      weight: 0.15
    base: 20.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.3
  coverage:
    artifact_dirs: 16
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 2.3
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 14.3
  previous_composite: 20.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getaleph/getaleph-2026-07-25T215715.png
security:
- kind: domain-security
  name: Getaleph Domain Security
  slug: getaleph-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getaleph
tags:
- Company
- Finance
- FP&A
- Financial Planning
- Data Consolidation
- Spreadsheets
- Dashboards
- Analytics
- Artificial Intelligence
- MCP
- Agents
website: https://www.getaleph.com/
---
