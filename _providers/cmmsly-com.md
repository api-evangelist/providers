---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: cmmsly-com Agentic Access
  operation_count: 18
  slug: cmmsly-com-agentic-access
  summary_line: 18 operations · 14 acting
api_count: 1
apis:
- baseURL: https://cmmsly.com
  baseurl_source: declared
  description: dataset
  name: cmmsly-com Dataset API
  slug: cmmsly-com-dataset-api
- baseURL: https://cmmsly.com
  baseurl_source: declared
  conformant_ops: 0
  description: The mcp API from cmmsly-com — 1 operation(s) for mcp.
  name: cmmsly-com MCP API
  slug: cmmsly-com-mcp-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/cmmsly-com/capabilities/cmmsly-com-capability-edges.yml
  title: cmmsly-com Business Capability Map
  type: CapabilityMap
  url: capabilities/cmmsly-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cmmsly-com/agentic-access/cmmsly-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cmmsly-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cmmsly-com/rules/cmmsly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/cmmsly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/cmmsly-com/vocabulary/cmmsly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cmmsly-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cmmsly-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://cmmsly.com/terms
- group: design
  href: https://artifacts.apis.io/cmmsly-com/errors/cmmsly-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cmmsly-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cmmsly-com/conformance/cmmsly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cmmsly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cmmsly-com/llms/cmmsly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cmmsly-com-llms.txt
- group: build
  href: https://artifacts.apis.io/cmmsly-com/mcp/cmmsly-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cmmsly-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cmmsly-com/mcp/cmmsly-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cmmsly-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cmmsly-com/well-known/cmmsly-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cmmsly-com-security.txt
- group: auth
  href: https://artifacts.apis.io/cmmsly-com/well-known/cmmsly-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cmmsly-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/cmmsly-com/well-known/cmmsly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cmmsly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/cmmsly-com/hosts/cmmsly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cmmsly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cmmsly-com/vendors/cmmsly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cmmsly-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cmmsly-com/authentication/cmmsly-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cmmsly-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cmmsly-com/security/cmmsly-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cmmsly-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cmmsly-com/security/cmmsly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cmmsly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cmmsly.com/
- group: docs
  title: ''
  type: APIReference
  url: https://cmmsly.com/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cmmsly.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cmmsly.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://cmmsly.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://cmmsly.com/contact/
- group: start
  title: ''
  type: GettingStarted
  url: https://cmmsly.com/tools/
- group: other
  href: https://artifacts.apis.io/cmmsly-com/privacy/cmmsly-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cmmsly-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/cmmsly-com/data-license/cmmsly-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cmmsly-com-data-license.yml
created: '2026-10-29'
description: Cmmsly provides a cloud‑based equipment maintenance management system that helps organizations track, schedule, and document maintenance activities. The platform offers free worksheets for pricing reactive work, planning schedules, and daily checks, enabling teams to estimate costs and improve asset reliability. Built around a register of equipment, Cmmsly delivers tools for maintenance logs, forklift checklists, and work order templates, all accessible via a web interface and an MCP‑style API.
image: https://cmmsly.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at cmmsly.com.
  name: cmmsly-com MCP Server
  slug: cmmsly-com-mcp-yml
modified: '2026-11-09'
name: cmmsly-com
nav: Providers
network: true
overview: 'cmmsly-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Dataset API and MCP API. Tagged areas include Company, CMMS, Maintenance, Equipment, and Software.


  The cmmsly-com catalog on APIs.io includes 1 Spectral governance ruleset.


  cmmsly-com''s developer surface includes authentication, API reference, pricing, support, getting-started guide, and 23 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: cmmsly-com API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: cmmsly-com-rules
screenshot: https://apis.io/screenshots/cmmsly-com/cmmsly-com-2026-11-03T124630.png
security:
- kind: authentication
  name: cmmsly-com Authentication
  slug: cmmsly-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: cmmsly-com Domain Security
  slug: cmmsly-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: cmmsly-com Vulnerability Disclosure
  slug: cmmsly-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 7
skills:
- name: cmmsly-com-dataset-columns
  slug: cmmsly-com-dataset_columns
  url: https://artifacts.apis.io/cmmsly-com/skills/cmmsly-com-dataset_columns.md
- name: cmmsly-com-dataset-compare
  slug: cmmsly-com-dataset_compare
  url: https://artifacts.apis.io/cmmsly-com/skills/cmmsly-com-dataset_compare.md
- name: cmmsly-com-dataset-provenance
  slug: cmmsly-com-dataset_provenance
  url: https://artifacts.apis.io/cmmsly-com/skills/cmmsly-com-dataset_provenance.md
- name: cmmsly-com-dataset-row
  slug: cmmsly-com-dataset_row
  url: https://artifacts.apis.io/cmmsly-com/skills/cmmsly-com-dataset_row.md
- name: cmmsly-com-dataset-search
  slug: cmmsly-com-dataset_search
  url: https://artifacts.apis.io/cmmsly-com/skills/cmmsly-com-dataset_search.md
- name: cmmsly-com-dataset-stats
  slug: cmmsly-com-dataset_stats
  url: https://artifacts.apis.io/cmmsly-com/skills/cmmsly-com-dataset_stats.md
- name: cmmsly-com-dataset-top
  slug: cmmsly-com-dataset_top
  url: https://artifacts.apis.io/cmmsly-com/skills/cmmsly-com-dataset_top.md
slug: cmmsly-com
tags:
- Company
- CMMS
- Maintenance
- Equipment
- Software
- Tools
website: https://cmmsly.com/
---
