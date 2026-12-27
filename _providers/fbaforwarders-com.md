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
- acting_count: 7
  human_in_the_loop: 0
  name: FBA Forwarders Agentic Access
  operation_count: 8
  slug: fbaforwarders-com-agentic-access
  summary_line: 8 operations · 7 acting
api_count: 1
apis:
- baseURL: https://fbaforwarders.com
  baseurl_source: declared
  description: enquiry
  name: FBA Forwarders Enquiry API
  slug: fbaforwarders-com-enquiry-api
- baseURL: https://fbaforwarders.com
  baseurl_source: declared
  description: compare
  name: FBA Forwarders Guide API
  slug: fbaforwarders-com-guide-api
- baseURL: https://fbaforwarders.com
  baseurl_source: declared
  description: The mcp API from FBA Forwarders — 1 operation(s) for mcp.
  name: FBA Forwarders MCP API
  slug: fbaforwarders-com-mcp-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/fbaforwarders-com/capabilities/fbaforwarders-com-capability-edges.yml
  title: FBA Forwarders Business Capability Map
  type: CapabilityMap
  url: capabilities/fbaforwarders-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fbaforwarders-com/agentic-access/fbaforwarders-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fbaforwarders-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/fbaforwarders-com/rules/fbaforwarders-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fbaforwarders-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fbaforwarders-com/vocabulary/fbaforwarders-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fbaforwarders-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fbaforwarders-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://fbaforwarders.com/terms
- group: design
  href: https://artifacts.apis.io/fbaforwarders-com/errors/fbaforwarders-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fbaforwarders-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fbaforwarders-com/conformance/fbaforwarders-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fbaforwarders-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fbaforwarders-com/llms/fbaforwarders-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fbaforwarders-com-llms.txt
- group: build
  href: https://artifacts.apis.io/fbaforwarders-com/mcp/fbaforwarders-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fbaforwarders-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fbaforwarders-com/mcp/fbaforwarders-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fbaforwarders-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fbaforwarders-com/well-known/fbaforwarders-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/fbaforwarders-com-security.txt
- group: agent
  href: https://artifacts.apis.io/fbaforwarders-com/well-known/fbaforwarders-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fbaforwarders-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fbaforwarders-com/hosts/fbaforwarders-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fbaforwarders-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fbaforwarders-com/vendors/fbaforwarders-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fbaforwarders-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fbaforwarders.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fbaforwarders.com/privacy/
- group: auth
  href: https://artifacts.apis.io/fbaforwarders-com/authentication/fbaforwarders-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fbaforwarders-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fbaforwarders-com/security/fbaforwarders-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/fbaforwarders-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/fbaforwarders-com/security/fbaforwarders-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fbaforwarders-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fbaforwarders.com/
created: '2026-11-07'
description: FBA Forwarders provides information and guidance for small businesses shipping goods from China to Amazon fulfillment centers in the USA. The site offers detailed comparisons of freight options, licensing requirements, labeling and carton limits, and advice on choosing a reliable forwarder. It emphasizes the role of the importer of record and helps sellers avoid costly last‑mile delivery issues.
image: https://fbaforwarders.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at fbaforwarders.com requiring an API key.
  name: FBA Forwarders MCP Server
  slug: fbaforwarders-com-mcp-yml
modified: '2026-11-09'
name: FBA Forwarders
nav: Providers
network: true
overview: 'FBA Forwarders publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Enquiry API, Guide API, and MCP API. Tagged areas include Company, Freight, Amazon, Logistics, and Small Business.


  The FBA Forwarders catalog on APIs.io includes 1 Spectral governance ruleset.


  FBA Forwarders'' developer surface includes authentication and 20 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: FBA Forwarders API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: fbaforwarders-com-rules
security:
- kind: authentication
  name: FBA Forwarders Authentication
  slug: fbaforwarders-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FBA Forwarders Domain Security
  slug: fbaforwarders-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FBA Forwarders Vulnerability Disclosure
  slug: fbaforwarders-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: fbaforwarders-com-mcp
  slug: fbaforwarders-com-mcp
  url: https://artifacts.apis.io/fbaforwarders-com/skills/fbaforwarders-com-mcp.md
slug: fbaforwarders-com
tags:
- Company
- Freight
- Amazon
- Logistics
- Small Business
website: https://fbaforwarders.com/
---
