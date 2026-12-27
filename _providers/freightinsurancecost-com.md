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
- acting_count: 4
  human_in_the_loop: 0
  name: freightinsurancecost-com Agentic Access
  operation_count: 5
  slug: freightinsurancecost-com-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://freightinsurancecost.com
  baseurl_source: declared
  description: enquiry
  name: freightinsurancecost-com Enquiry API
  slug: freightinsurancecost-com-enquiry-api
- baseURL: https://freightinsurancecost.com
  baseurl_source: declared
  description: The mcp API from freightinsurancecost-com — 1 operation(s) for mcp.
  name: freightinsurancecost-com MCP API
  slug: freightinsurancecost-com-mcp-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/freightinsurancecost-com/capabilities/freightinsurancecost-com-capability-edges.yml
  title: freightinsurancecost-com Business Capability Map
  type: CapabilityMap
  url: capabilities/freightinsurancecost-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freightinsurancecost-com/agentic-access/freightinsurancecost-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freightinsurancecost-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/freightinsurancecost-com/rules/freightinsurancecost-com-rules.yml
  title: ''
  type: Spectral
  url: rules/freightinsurancecost-com-rules.yml
- group: design
  href: https://artifacts.apis.io/freightinsurancecost-com/vocabulary/freightinsurancecost-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freightinsurancecost-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/freightinsurancecost-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://freightinsurancecost.com/terms
- group: design
  href: https://artifacts.apis.io/freightinsurancecost-com/errors/freightinsurancecost-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freightinsurancecost-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freightinsurancecost-com/conformance/freightinsurancecost-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freightinsurancecost-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freightinsurancecost-com/llms/freightinsurancecost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freightinsurancecost-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/freightinsurancecost-com/mcp/freightinsurancecost-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freightinsurancecost-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/freightinsurancecost-com/well-known/freightinsurancecost-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freightinsurancecost-com-security.txt
- group: agent
  href: https://artifacts.apis.io/freightinsurancecost-com/well-known/freightinsurancecost-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freightinsurancecost-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/freightinsurancecost-com/hosts/freightinsurancecost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freightinsurancecost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freightinsurancecost-com/vendors/freightinsurancecost-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freightinsurancecost-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freightinsurancecost.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freightinsurancecost.com/privacy/
- group: auth
  href: https://artifacts.apis.io/freightinsurancecost-com/authentication/freightinsurancecost-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freightinsurancecost-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/freightinsurancecost-com/security/freightinsurancecost-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freightinsurancecost-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freightinsurancecost-com/security/freightinsurancecost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freightinsurancecost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freightinsurancecost.com/
created: '2026-11-08'
description: 'freightinsurancecost-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://freightinsurancecost.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at freightinsurancecost.com.
  name: freightinsurancecost-com MCP Server
  slug: freightinsurancecost-com-mcp-yml
modified: '2026-11-09'
name: freightinsurancecost-com
nav: Providers
network: true
overview: 'freightinsurancecost-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Enquiry API and MCP API. Tagged areas include Marine cargo insurance, Freight Forwarding, and Insurance information.


  The freightinsurancecost-com catalog on APIs.io includes 1 Spectral governance ruleset.


  freightinsurancecost-com''s developer surface includes authentication and 19 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: freightinsurancecost-com API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: freightinsurancecost-com-rules
screenshot: https://apis.io/screenshots/freightinsurancecost-com/freightinsurancecost-com-2026-12-08T210823.png
security:
- kind: authentication
  name: freightinsurancecost-com Authentication
  slug: freightinsurancecost-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: freightinsurancecost-com Domain Security
  slug: freightinsurancecost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: freightinsurancecost-com Vulnerability Disclosure
  slug: freightinsurancecost-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: freightinsurancecost-com-enquiry
  slug: freightinsurancecost-com-enquiry
  url: https://artifacts.apis.io/freightinsurancecost-com/skills/freightinsurancecost-com-enquiry.md
slug: freightinsurancecost-com
tags:
- Marine cargo insurance
- Freight Forwarding
- Insurance information
website: https://freightinsurancecost.com/
---
