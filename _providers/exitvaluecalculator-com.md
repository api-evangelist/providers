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
- acting_count: 5
  human_in_the_loop: 0
  name: Exit Value Calculator Agentic Access
  operation_count: 7
  slug: exitvaluecalculator-com-agentic-access
  summary_line: 7 operations · 5 acting
api_count: 1
apis:
- baseURL: https://exitvaluecalculator.com
  baseurl_source: declared
  description: calculator
  name: Exit Value Calculator Calculator API
  slug: exitvaluecalculator-com-calculator-api
- baseURL: https://exitvaluecalculator.com
  baseurl_source: declared
  description: enquiry
  name: Exit Value Calculator Enquiry API
  slug: exitvaluecalculator-com-enquiry-api
- baseURL: https://exitvaluecalculator.com
  baseurl_source: declared
  description: The mcp API from Exit Value Calculator — 1 operation(s) for mcp.
  name: Exit Value Calculator MCP API
  slug: exitvaluecalculator-com-mcp-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/exitvaluecalculator-com/capabilities/exitvaluecalculator-com-capability-edges.yml
  title: Exit Value Calculator Business Capability Map
  type: CapabilityMap
  url: capabilities/exitvaluecalculator-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/exitvaluecalculator-com/agentic-access/exitvaluecalculator-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exitvaluecalculator-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/exitvaluecalculator-com/rules/exitvaluecalculator-com-rules.yml
  title: ''
  type: Spectral
  url: rules/exitvaluecalculator-com-rules.yml
- group: design
  href: https://artifacts.apis.io/exitvaluecalculator-com/vocabulary/exitvaluecalculator-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exitvaluecalculator-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exitvaluecalculator-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://exitvaluecalculator.com/terms
- group: design
  href: https://artifacts.apis.io/exitvaluecalculator-com/errors/exitvaluecalculator-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exitvaluecalculator-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exitvaluecalculator-com/conformance/exitvaluecalculator-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exitvaluecalculator-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exitvaluecalculator-com/llms/exitvaluecalculator-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exitvaluecalculator-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/exitvaluecalculator-com/mcp/exitvaluecalculator-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exitvaluecalculator-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/exitvaluecalculator-com/well-known/exitvaluecalculator-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exitvaluecalculator-com-security.txt
- group: agent
  href: https://artifacts.apis.io/exitvaluecalculator-com/well-known/exitvaluecalculator-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exitvaluecalculator-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/exitvaluecalculator-com/hosts/exitvaluecalculator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exitvaluecalculator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/exitvaluecalculator-com/vendors/exitvaluecalculator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exitvaluecalculator-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exitvaluecalculator.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exitvaluecalculator.com/privacy/
- group: auth
  href: https://artifacts.apis.io/exitvaluecalculator-com/authentication/exitvaluecalculator-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exitvaluecalculator-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/exitvaluecalculator-com/security/exitvaluecalculator-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exitvaluecalculator-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exitvaluecalculator-com/security/exitvaluecalculator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exitvaluecalculator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exitvaluecalculator.com/
created: '2026-11-07'
description: Exit Value Calculator provides a Business Asset Disposal Relief (BADR) calculator for UK businesses, allowing users to estimate capital gains tax after applying the 18% relief rate effective from 6 April 2026. The tool offers free calculations, detailed FAQs, and contact support for enquiries, reflecting the organization’s focus on financial planning and tax optimization for business owners.
image: https://exitvaluecalculator.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at exitvaluecalculator.com.
  name: Exit Value Calculator MCP Server
  slug: exitvaluecalculator-com-mcp-yml
modified: '2026-11-09'
name: Exit Value Calculator
nav: Providers
network: true
overview: 'Exit Value Calculator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Calculator API, Enquiry API, and MCP API. Tagged areas include Company, Finance, Tax, Calculator, and United Kingdom.


  The Exit Value Calculator catalog on APIs.io includes 1 Spectral governance ruleset.


  Exit Value Calculator''s developer surface includes authentication and 19 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Exit Value Calculator API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: exitvaluecalculator-com-rules
security:
- kind: authentication
  name: Exit Value Calculator Authentication
  slug: exitvaluecalculator-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Exit Value Calculator Domain Security
  slug: exitvaluecalculator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Exit Value Calculator Vulnerability Disclosure
  slug: exitvaluecalculator-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: exitvaluecalculator-com-calculator-workflow
  slug: exitvaluecalculator-com-calculator-workflow
  url: https://artifacts.apis.io/exitvaluecalculator-com/skills/exitvaluecalculator-com-calculator-workflow.md
- name: exitvaluecalculator-com-enquiry-create
  slug: exitvaluecalculator-com-enquiry-create
  url: https://artifacts.apis.io/exitvaluecalculator-com/skills/exitvaluecalculator-com-enquiry-create.md
slug: exitvaluecalculator-com
tags:
- Company
- Finance
- Tax
- Calculator
- United Kingdom
website: https://exitvaluecalculator.com/
---
