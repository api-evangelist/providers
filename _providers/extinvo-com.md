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
  name: Extinvo Agentic Access
  operation_count: 9
  slug: extinvo-com-agentic-access
  summary_line: 9 operations · 7 acting
api_count: 1
apis:
- baseURL: https://extinvo.com
  baseurl_source: declared
  description: dataset
  name: Extinvo Dataset API
  slug: extinvo-com-dataset-api
- baseURL: https://extinvo.com
  baseurl_source: declared
  description: The mcp API from Extinvo — 1 operation(s) for mcp.
  name: Extinvo MCP API
  slug: extinvo-com-mcp-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/extinvo-com/capabilities/extinvo-com-capability-edges.yml
  title: Extinvo Business Capability Map
  type: CapabilityMap
  url: capabilities/extinvo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/extinvo-com/agentic-access/extinvo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/extinvo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/extinvo-com/plans/extinvo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/extinvo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/extinvo-com/rules/extinvo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/extinvo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/extinvo-com/vocabulary/extinvo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/extinvo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/extinvo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://extinvo.com/terms
- group: design
  href: https://artifacts.apis.io/extinvo-com/errors/extinvo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/extinvo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/extinvo-com/conformance/extinvo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/extinvo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/extinvo-com/llms/extinvo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extinvo-com-llms.txt
- group: build
  href: https://artifacts.apis.io/extinvo-com/mcp/extinvo-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/extinvo-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/extinvo-com/mcp/extinvo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/extinvo-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/extinvo-com/well-known/extinvo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/extinvo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/extinvo-com/well-known/extinvo-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/extinvo-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/extinvo-com/well-known/extinvo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/extinvo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/extinvo-com/hosts/extinvo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/extinvo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/extinvo-com/vendors/extinvo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/extinvo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://extinvo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://extinvo.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://extinvo.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://extinvo.com/pricing/
- group: auth
  href: https://artifacts.apis.io/extinvo-com/authentication/extinvo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/extinvo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/extinvo-com/security/extinvo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/extinvo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/extinvo-com/security/extinvo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extinvo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://extinvo.com/
created: '2026-11-07'
description: Extinvo provides free worksheets for fire extinguisher barcode inspection and offers a paid plan to track equipment checks, dates, and compliance. Founded in 2026, the platform helps safety professionals manage fire equipment inspections efficiently with digital tools and reporting features.
image: https://extinvo.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at extinvo.com.
  name: Extinvo MCP Server
  slug: extinvo-com-mcp-yml
modified: '2026-11-09'
name: Extinvo
nav: Providers
network: true
overview: 'Extinvo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Dataset API and MCP API. Tagged areas include Company, Fire Safety, Inspection, Software, and Tools.


  The Extinvo catalog on APIs.io includes 1 Spectral governance ruleset.


  Extinvo''s developer surface includes support, pricing, authentication, and 22 more developer resources.'
plans:
- name: Extinvo Plans Pricing
  plan_count: 2
  slug: extinvo-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Extinvo API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: extinvo-com-rules
security:
- kind: authentication
  name: Extinvo Authentication
  slug: extinvo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Extinvo Domain Security
  slug: extinvo-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Extinvo Vulnerability Disclosure
  slug: extinvo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: dataset-search
  slug: extinvo-com-dataset_search
  url: https://artifacts.apis.io/extinvo-com/skills/extinvo-com-dataset_search.md
slug: extinvo-com
tags:
- Company
- Fire Safety
- Inspection
- Software
- Tools
website: https://extinvo.com/
---
