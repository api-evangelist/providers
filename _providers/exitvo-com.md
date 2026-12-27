---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Exitvo Agentic Access
  operation_count: 9
  slug: exitvo-com-agentic-access
  summary_line: 9 operations · 7 acting
api_count: 1
apis:
- baseURL: https://exitvo.com
  baseurl_source: declared
  description: dataset
  name: Exitvo Dataset API
  slug: exitvo-com-dataset-api
- baseURL: https://exitvo.com
  baseurl_source: declared
  description: The mcp API from Exitvo — 1 operation(s) for mcp.
  name: Exitvo MCP API
  slug: exitvo-com-mcp-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/exitvo-com/capabilities/exitvo-com-capability-edges.yml
  title: Exitvo Business Capability Map
  type: CapabilityMap
  url: capabilities/exitvo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/exitvo-com/agentic-access/exitvo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exitvo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/exitvo-com/plans/exitvo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exitvo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/exitvo-com/rules/exitvo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/exitvo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/exitvo-com/vocabulary/exitvo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exitvo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exitvo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://exitvo.com/terms
- group: design
  href: https://artifacts.apis.io/exitvo-com/errors/exitvo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exitvo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exitvo-com/conformance/exitvo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exitvo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exitvo-com/llms/exitvo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exitvo-com-llms.txt
- group: build
  href: https://artifacts.apis.io/exitvo-com/mcp/exitvo-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/exitvo-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/exitvo-com/mcp/exitvo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exitvo-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/exitvo-com/well-known/exitvo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exitvo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/exitvo-com/well-known/exitvo-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exitvo-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/exitvo-com/well-known/exitvo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exitvo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/exitvo-com/hosts/exitvo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exitvo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/exitvo-com/vendors/exitvo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exitvo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exitvo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://exitvo.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exitvo.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://exitvo.com/pricing/
- group: auth
  href: https://artifacts.apis.io/exitvo-com/authentication/exitvo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exitvo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/exitvo-com/security/exitvo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exitvo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exitvo-com/security/exitvo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exitvo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exitvo.com/
created: '2026-11-07'
description: Exitvo provides tools and checklists for business owners looking to sell their business. It offers a comprehensive owner’s checklist, document templates, valuation guides, and SaaS valuation tools to help streamline the sale process and ensure owners gather all necessary information for potential buyers. The platform also includes pricing information and support resources.
image: https://exitvo.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at exitvo.com.
  name: Exitvo MCP Server
  slug: exitvo-com-mcp-yml
modified: '2026-11-09'
name: Exitvo
nav: Providers
network: true
overview: 'Exitvo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Dataset API and MCP API. Tagged areas include Company, Business, Tools, Checklist, and Valuation.


  The Exitvo catalog on APIs.io includes 1 Spectral governance ruleset.


  Exitvo''s developer surface includes support, pricing, authentication, and 22 more developer resources.'
plans:
- name: Exitvo Plans Pricing
  plan_count: 2
  slug: exitvo-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Exitvo API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: exitvo-com-rules
security:
- kind: authentication
  name: Exitvo Authentication
  slug: exitvo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Exitvo Domain Security
  slug: exitvo-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Exitvo Vulnerability Disclosure
  slug: exitvo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: dataset-tools
  slug: exitvo-com-dataset-tools
  url: https://artifacts.apis.io/exitvo-com/skills/exitvo-com-dataset-tools.md
slug: exitvo-com
tags:
- Company
- Business
- Tools
- Checklist
- Valuation
website: https://exitvo.com/
---
