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
    mcp_registry_listing: listed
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
  score: 4.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/agile-today-org/llms/agile-today-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agile-today-org-llms.txt
- group: build
  href: https://artifacts.apis.io/agile-today-org/mcp/agile-today-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agile-today-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agile-today-org/mcp/agile-today-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agile-today-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/agile-today-org/hosts/agile-today-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agile-today-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/agile-today-org/vendors/agile-today-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agile-today-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agile-today-org/security/agile-today-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agile-today-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agile-today.org/
- group: docs
  title: ''
  type: Documentation
  url: https://agile-today.org/en/
- group: docs
  title: ''
  type: APIReference
  url: https://agile-today.org/api/mcp
- group: company
  title: ''
  type: Blog
  url: https://agile-today.org/en/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agile-today.org/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agile-today.org/en/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://agile-today.org/en/about
- group: commercial
  href: https://artifacts.apis.io/agile-today-org/terms/agile-today-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agile-today-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agile-today-org/privacy/agile-today-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agile-today-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agile-today-org/eligibility/agile-today-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agile-today-org-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/agile-today-org/data-license/agile-today-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agile-today-org-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract found despite documentation page at https://agile-today.org/api returning 404.
  evidence:
  - status: 404
    url: https://agile-today.org/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-01'
description: Agile Today provides a methodology graph for AI agents to manage projects through a structured set of gates and stages. The platform integrates practices from PMBOK®, PRINCE2®, Scrum, Kanban, and BABOK®, offering reproducible, traceable decision support for hybrid delivery, complex scopes, and fixed‑price contracts. It is a public beta, free, with no sign‑up required, and includes an MCP endpoint with read‑only tools for AI integration.
image: https://agile-today.org/opengraph-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at agile-today.org.
  name: Agile Today MCP Server
  slug: agile-today-org-mcp-yml
modified: '2026-11-01'
name: Agile Today
nav: Providers
network: true
overview: 'Agile Today is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Project Management, AI Integration, Methodology, Open Source, and Public Beta.


  Agile Today''s developer surface includes documentation, API reference, engineering blog, getting-started guide, and 13 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 16.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 17.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.14
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 26.7
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agile-today-org/agile-today-org-2026-12-08T091918.png
security:
- kind: domain-security
  name: Agile Today Domain Security
  slug: agile-today-org-domain-security
  summary_line: TLSv1.3 · HSTS
slug: agile-today-org
tags:
- Project Management
- AI Integration
- Methodology
- Open Source
- Public Beta
website: https://agile-today.org/
---
