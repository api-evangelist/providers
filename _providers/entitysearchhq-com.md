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
- acting_count: 10
  human_in_the_loop: 0
  name: EntitySearch HQ Agentic Access
  operation_count: 12
  slug: entitysearchhq-com-agentic-access
  summary_line: 12 operations · 10 acting
api_count: 1
apis:
- baseURL: https://entitysearchhq.com
  baseurl_source: declared
  description: dataset
  name: EntitySearch HQ Dataset API
  slug: entitysearchhq-com-dataset-api
- baseURL: https://entitysearchhq.com
  baseurl_source: declared
  description: enquiry
  name: EntitySearch HQ Enquiry API
  slug: entitysearchhq-com-enquiry-api
- baseURL: https://entitysearchhq.com
  baseurl_source: declared
  description: The mcp API from EntitySearch HQ — 1 operation(s) for mcp.
  name: EntitySearch HQ MCP API
  slug: entitysearchhq-com-mcp-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/entitysearchhq-com/capabilities/entitysearchhq-com-capability-edges.yml
  title: EntitySearch HQ Business Capability Map
  type: CapabilityMap
  url: capabilities/entitysearchhq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/entitysearchhq-com/agentic-access/entitysearchhq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/entitysearchhq-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/entitysearchhq-com/rules/entitysearchhq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/entitysearchhq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/entitysearchhq-com/vocabulary/entitysearchhq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/entitysearchhq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/entitysearchhq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://entitysearchhq.com/terms
- group: design
  href: https://artifacts.apis.io/entitysearchhq-com/errors/entitysearchhq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/entitysearchhq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/entitysearchhq-com/conformance/entitysearchhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entitysearchhq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entitysearchhq-com/llms/entitysearchhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entitysearchhq-com-llms.txt
- group: build
  href: https://artifacts.apis.io/entitysearchhq-com/mcp/entitysearchhq-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/entitysearchhq-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/entitysearchhq-com/mcp/entitysearchhq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/entitysearchhq-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/entitysearchhq-com/well-known/entitysearchhq-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entitysearchhq-com-security.txt
- group: agent
  href: https://artifacts.apis.io/entitysearchhq-com/well-known/entitysearchhq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entitysearchhq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/entitysearchhq-com/hosts/entitysearchhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entitysearchhq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/entitysearchhq-com/vendors/entitysearchhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/entitysearchhq-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entitysearchhq.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://entitysearchhq.com/registers/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entitysearchhq.com/privacy/
- group: auth
  href: https://artifacts.apis.io/entitysearchhq-com/authentication/entitysearchhq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/entitysearchhq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/entitysearchhq-com/security/entitysearchhq-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entitysearchhq-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entitysearchhq-com/security/entitysearchhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entitysearchhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entitysearchhq.com/
created: '2026-11-06'
description: EntitySearch HQ provides a comprehensive index of official US state and federal business entity registers. It aggregates direct search links, verified facts, and fee information from 52 government sources, offering users accurate, sourced data for entity searches across all states, the IRS, and the SEC.
image: https://entitysearchhq.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at entitysearchhq.com.
  name: EntitySearch HQ MCP Server
  slug: entitysearchhq-com-mcp-yml
modified: '2026-11-09'
name: EntitySearch HQ
nav: Providers
network: true
overview: 'EntitySearch HQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Dataset API, Enquiry API, and MCP API. Tagged areas include Data, Government, US, Entity Search, and Business.


  The EntitySearch HQ catalog on APIs.io includes 1 Spectral governance ruleset.


  EntitySearch HQ''s developer surface includes signup flow, authentication, and 20 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: EntitySearch HQ API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 6
  slug: entitysearchhq-com-rules
security:
- kind: authentication
  name: EntitySearch HQ Authentication
  slug: entitysearchhq-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: EntitySearch HQ Domain Security
  slug: entitysearchhq-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: EntitySearch HQ Vulnerability Disclosure
  slug: entitysearchhq-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: entitysearchhq-com-dataset-search-and-retrieve
  slug: entitysearchhq-com-dataset-search-and-retrieve
  url: https://artifacts.apis.io/entitysearchhq-com/skills/entitysearchhq-com-dataset-search-and-retrieve.md
- name: entitysearchhq-com-enquiry-process
  slug: entitysearchhq-com-enquiry-process
  url: https://artifacts.apis.io/entitysearchhq-com/skills/entitysearchhq-com-enquiry-process.md
slug: entitysearchhq-com
tags:
- Data
- Government
- US
- Entity Search
- Business
website: https://entitysearchhq.com/
---
