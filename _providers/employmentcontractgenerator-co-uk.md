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
- acting_count: 1
  human_in_the_loop: 0
  name: Employment Contract Generator Agentic Access
  operation_count: 1
  slug: employmentcontractgenerator-co-uk-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Employment Contract Generator API providing MCP tools for contract generation.
  name: Employment Contract Generator API
  slug: employment-contract-generator-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/agentic-access/employmentcontractgenerator-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/employmentcontractgenerator-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/rules/employmentcontractgenerator-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/employmentcontractgenerator-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/vocabulary/employmentcontractgenerator-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/employmentcontractgenerator-co-uk-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://employmentcontractgenerator.co.uk/terms
- group: design
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/errors/employmentcontractgenerator-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/employmentcontractgenerator-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/conformance/employmentcontractgenerator-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/employmentcontractgenerator-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/llms/employmentcontractgenerator-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/employmentcontractgenerator-co-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/mcp/employmentcontractgenerator-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/employmentcontractgenerator-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/mcp/employmentcontractgenerator-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/employmentcontractgenerator-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/well-known/employmentcontractgenerator-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/employmentcontractgenerator-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/well-known/employmentcontractgenerator-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/employmentcontractgenerator-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/hosts/employmentcontractgenerator-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/employmentcontractgenerator-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/vendors/employmentcontractgenerator-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/employmentcontractgenerator-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://employmentcontractgenerator.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://employmentcontractgenerator.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/authentication/employmentcontractgenerator-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/employmentcontractgenerator-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/security/employmentcontractgenerator-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/employmentcontractgenerator-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/employmentcontractgenerator-co-uk/security/employmentcontractgenerator-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/employmentcontractgenerator-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://employmentcontractgenerator.co.uk/
created: '2026-11-06'
description: Employment Contract Generator provides UK employment contract templates and guidance, detailing the mandatory particulars required on day one, optional clauses, and variations by engagement type. The site explains legal requirements, offers downloadable templates, and helps employers ensure compliance with UK employment law.
image: https://employmentcontractgenerator.co.uk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at employmentcontractgenerator.co.uk.
  name: Employment Contract Generator MCP Server
  slug: employmentcontractgenerator-co-uk-mcp-yml
modified: '2026-11-09'
name: Employment Contract Generator
nav: Providers
network: true
overview: 'Employment Contract Generator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Employment, United Kingdom, Contracts, Legal, and Templates.


  The Employment Contract Generator catalog on APIs.io includes 1 Spectral governance ruleset.


  Employment Contract Generator''s developer surface includes authentication and 18 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Employment Contract Generator API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: employmentcontractgenerator-co-uk-rules
security:
- kind: authentication
  name: Employment Contract Generator Authentication
  slug: employmentcontractgenerator-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Employment Contract Generator Domain Security
  slug: employmentcontractgenerator-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Employment Contract Generator Vulnerability Disclosure
  slug: employmentcontractgenerator-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: employmentcontractgenerator-co-uk
tags:
- Employment
- United Kingdom
- Contracts
- Legal
- Templates
- Human Resources
website: https://employmentcontractgenerator.co.uk/
---
