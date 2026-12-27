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
  name: Data Room Picker Agentic Access
  operation_count: 8
  slug: dataroompicker-com-agentic-access
  summary_line: 8 operations · 7 acting
api_count: 1
apis:
- baseURL: https://dataroompicker.com
  baseurl_source: declared
  description: enquiry
  name: Data Room Picker Enquiry API
  slug: dataroompicker-com-enquiry-api
- baseURL: https://dataroompicker.com
  baseurl_source: declared
  description: compare
  name: Data Room Picker Guide API
  slug: dataroompicker-com-guide-api
- baseURL: https://dataroompicker.com
  baseurl_source: declared
  description: The mcp API from Data Room Picker — 1 operation(s) for mcp.
  name: Data Room Picker MCP API
  slug: dataroompicker-com-mcp-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/dataroompicker-com/capabilities/dataroompicker-com-capability-edges.yml
  title: Data Room Picker Business Capability Map
  type: CapabilityMap
  url: capabilities/dataroompicker-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dataroompicker-com/agentic-access/dataroompicker-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dataroompicker-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/dataroompicker-com/rules/dataroompicker-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dataroompicker-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dataroompicker-com/vocabulary/dataroompicker-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dataroompicker-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dataroompicker-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://dataroompicker.com/terms
- group: design
  href: https://artifacts.apis.io/dataroompicker-com/errors/dataroompicker-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dataroompicker-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dataroompicker-com/conformance/dataroompicker-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dataroompicker-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dataroompicker-com/llms/dataroompicker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dataroompicker-com-llms.txt
- group: build
  href: https://artifacts.apis.io/dataroompicker-com/mcp/dataroompicker-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dataroompicker-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dataroompicker-com/mcp/dataroompicker-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dataroompicker-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dataroompicker-com/well-known/dataroompicker-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dataroompicker-com-security.txt
- group: agent
  href: https://artifacts.apis.io/dataroompicker-com/well-known/dataroompicker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dataroompicker-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dataroompicker-com/hosts/dataroompicker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dataroompicker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dataroompicker-com/vendors/dataroompicker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dataroompicker-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dataroompicker.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dataroompicker.com/privacy/
- group: auth
  href: https://artifacts.apis.io/dataroompicker-com/authentication/dataroompicker-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dataroompicker-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dataroompicker-com/security/dataroompicker-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dataroompicker-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dataroompicker-com/security/dataroompicker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dataroompicker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dataroompicker.com/
created: '2026-11-05'
description: Data Room Picker provides a curated comparison and pricing analysis of virtual data room software vendors. It aggregates pricing models, billing units, and feature details across providers, offering insights into cost structures such as flat monthly fees, data volume pricing, and deal‑based pricing. The site also includes FAQs, a pricing guide, and links to vendor resources, helping users understand and compare data room solutions for M&A due diligence and other secure document sharing needs.
image: https://dataroompicker.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at dataroompicker.com requiring an API key.
  name: Data Room Picker MCP Server
  slug: dataroompicker-com-mcp-yml
modified: '2026-11-09'
name: Data Room Picker
nav: Providers
network: true
overview: 'Data Room Picker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Enquiry API, Guide API, and MCP API. Tagged areas include Data, Pricing, Virtual Data Room, Comparison, and M&A.


  The Data Room Picker catalog on APIs.io includes 1 Spectral governance ruleset.


  Data Room Picker''s developer surface includes authentication and 20 more developer resources.'
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Data Room Picker API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: dataroompicker-com-rules
security:
- kind: authentication
  name: Data Room Picker Authentication
  slug: dataroompicker-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Data Room Picker Domain Security
  slug: dataroompicker-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Data Room Picker Vulnerability Disclosure
  slug: dataroompicker-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: dataroompicker-com-enquiry-workflow
  slug: dataroompicker-com-enquiry-workflow
  url: https://artifacts.apis.io/dataroompicker-com/skills/dataroompicker-com-enquiry-workflow.md
slug: dataroompicker-com
tags:
- Data
- Pricing
- Virtual Data Room
- Comparison
- M&A
website: https://dataroompicker.com/
---
