---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Open-source (MIT) Model Context Protocol server that runs locally over stdio and exposes a folder of markdown files (the br8n brain: how-we-work, decisions, exceptions, handoffs, voice) to any MCP cli'
  name: br8n MCP Server
  slug: br8n-mcp-server
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/br8n-io/conventions/br8n-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/br8n-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/br8n-io/security/br8n-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/br8n-io-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/br8n-io/llms/br8n-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/br8n-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/br8n-io/mcp/br8n-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/br8n-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/br8n-io/hosts/br8n-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/br8n-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/br8n-io/vendors/br8n-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/br8n-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/br8n-io/packages/br8n-io-packages.yml
  title: ''
  type: SDKs
  url: packages/br8n-io-packages.yml
- group: build
  href: https://artifacts.apis.io/br8n-io/packages/br8n-io-packages.yml
  title: ''
  type: Packages
  url: packages/br8n-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/br8n-io/security/br8n-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/br8n-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://br8n.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://br8n.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://br8n.io/field-notes
- group: operate
  title: ''
  type: Contact
  url: https://br8n.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Branded-Mayhem-Collective-LLC
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Branded-Mayhem-Collective-LLC/br8n#readme
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://br8n.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://br8n.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://brandedmayhemcollective.com/trust
- group: other
  title: ''
  type: DataResidency
  url: https://brandedmayhemcollective.com/trust
created: '2026-12-24'
description: BR8N (br8n) is the AI delivery practice of Branded Mayhem Collective LLC, a Richardson, Texas holding company. It helps companies rethink roles, workflows and systems as AI changes what people can do, selling a paid Working Intelligence Audit and a Company Install that combine work design, AI implementation and people development. Its open, MIT-licensed part is a plain-files markdown 'brain' template and a local stdio MCP server, published to npm as @br8n/mcp and to the official MCP Registry as io.br8n/mcp, that lets any model list, read and search a company's working memory and cite the source file and line.
image: https://br8n.io/site/homepage-20261005-clean-film/01-time-given-back-1536.webp
layout: provider
mcp_servers:
- description: 'Owned, portable working memory: a plain-files markdown brain any model can read and cite.'
  name: BR8N MCP Server
  slug: io-br8n-mcp
modified: '2026-12-24'
name: BR8N
nav: Providers
network: true
overview: 'BR8N is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Implementation, MCP, Knowledge Management, and Work Design.


  BR8N''s developer surface includes engineering blog, documentation, and 17 more developer resources.'
plans:
- name: BR8N Plans Pricing
  plan_count: 0
  slug: br8n-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: BR8N Rate Limits
  slug: br8n-io-rate-limits
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 13.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 63.3
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BR8N Domain Security
  slug: br8n-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BR8N Trust Center
  slug: br8n-io-trust-center
  summary_line: trust center published
slug: br8n-io
tags:
- Company
- AI Implementation
- MCP
- Knowledge Management
- Work Design
- Consulting
- Open Source
website: https://br8n.io/
---
