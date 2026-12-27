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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: PrintFriendly Agentic Access
  operation_count: 1
  slug: printfriendly-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Convert web pages, HTML or Markdown into PDF, Word, Markdown, JSON, HTML or text.
  name: PrintFriendly API
  slug: printfriendly-api
- baseURL: https://api.printfriendly.com
  baseurl_source: declared
  description: The unified endpoint.
  name: PrintFriendly Convert API
  slug: printfriendly-com-convert-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/printfriendly-com/data-model/printfriendly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/printfriendly-com-data-model.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.printfriendly.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.printfriendly.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://www.printfriendly.com/llms.txt
- group: agent
  href: https://artifacts.apis.io/printfriendly-com/agentic-access/printfriendly-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/printfriendly-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/printfriendly-com/rules/printfriendly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/printfriendly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/printfriendly-com/vocabulary/printfriendly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/printfriendly-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/printfriendly-com/conformance/printfriendly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/printfriendly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/printfriendly-com/llms/printfriendly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/printfriendly-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/printfriendly-com/mcp/printfriendly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/printfriendly-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/printfriendly-com/well-known/printfriendly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/printfriendly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/printfriendly-com/hosts/printfriendly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/printfriendly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/printfriendly-com/vendors/printfriendly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/printfriendly-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/printfriendly-com/packages/printfriendly-com-packages.yml
  title: ''
  type: SDKs
  url: packages/printfriendly-com-packages.yml
- group: build
  href: https://artifacts.apis.io/printfriendly-com/packages/printfriendly-com-packages.yml
  title: ''
  type: Packages
  url: packages/printfriendly-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.printfriendly.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.printfriendly.com</code
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/printfriendly
- group: auth
  href: https://artifacts.apis.io/printfriendly-com/security/printfriendly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/printfriendly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.printfriendly.com/
- group: operate
  title: ''
  type: Support
  url: https://www.printfriendly.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.printfriendly.com/blog
created: '2026-11-21'
description: PrintFriendly provides tools to print web pages without ads and to save any web page as PDF. Since 2009 it offers a suite of PDF tools including ad removal, full‑page screenshots, AI‑chat PDF conversion, and integrations for browsers, cloud storage, and e‑readers. The service helps reduce waste and improve document workflow for teachers, students, and professionals.
image: https://www.printfriendly.com/og-card.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.printfriendly.com.
  name: PrintFriendly MCP Server
  slug: printfriendly-com-mcp-yml
modified: '2026-11-21'
name: PrintFriendly
nav: Providers
network: true
overview: 'PrintFriendly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Convert API, and 1 more. Tagged areas include Print Friendly, PDF, Advertising Removal, and Productivity.


  The PrintFriendly catalog on APIs.io includes 1 Spectral governance ruleset.


  PrintFriendly''s developer surface includes API reference, support, engineering blog, and 19 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: PrintFriendly API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: printfriendly-com-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.23
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 54.7
    developer_ergonomics: 25.6
    discoverability: 66.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: PrintFriendly Domain Security
  slug: printfriendly-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: printfriendly-com
tags:
- Print Friendly
- PDF
- Advertising Removal
- Productivity
website: https://www.printfriendly.com/
---
