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
  name: Employment Rights Checker Agentic Access
  operation_count: 1
  slug: employmentrightschecker-co-uk-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Employment Rights Checker API provides tools via MCP to check UK employment rights.
  name: Employment Rights Checker API
  slug: employment-rights-checker-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/agentic-access/employmentrightschecker-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/employmentrightschecker-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/rules/employmentrightschecker-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/employmentrightschecker-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/vocabulary/employmentrightschecker-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/employmentrightschecker-co-uk-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://employmentrightschecker.co.uk/terms
- group: design
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/errors/employmentrightschecker-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/employmentrightschecker-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/conformance/employmentrightschecker-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/employmentrightschecker-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/llms/employmentrightschecker-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/employmentrightschecker-co-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/mcp/employmentrightschecker-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/employmentrightschecker-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/mcp/employmentrightschecker-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/employmentrightschecker-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/well-known/employmentrightschecker-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/employmentrightschecker-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/well-known/employmentrightschecker-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/employmentrightschecker-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/hosts/employmentrightschecker-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/employmentrightschecker-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/vendors/employmentrightschecker-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/employmentrightschecker-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://employmentrightschecker.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://employmentrightschecker.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/authentication/employmentrightschecker-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/employmentrightschecker-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/security/employmentrightschecker-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/employmentrightschecker-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/employmentrightschecker-co-uk/security/employmentrightschecker-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/employmentrightschecker-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://employmentrightschecker.co.uk/
created: '2026-11-06'
description: Employment Rights Checker provides a free online tool that helps UK workers quickly understand their statutory employment rights, including holiday entitlement, notice periods, unfair dismissal thresholds, and flexible working. The service aggregates up‑to‑date information from government legislation such as the Employment Rights Act 1996 and recent amendments, presenting it in plain language and offering links to detailed guidance.
image: https://employmentrightschecker.co.uk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at employmentrightschecker.co.uk.
  name: Employment Rights Checker MCP Server
  slug: employmentrightschecker-co-uk-mcp-yml
modified: '2026-11-09'
name: Employment Rights Checker
nav: Providers
network: true
overview: 'Employment Rights Checker is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Employment, Rights, United Kingdom, Human Resources, and Government.


  The Employment Rights Checker catalog on APIs.io includes 1 Spectral governance ruleset.


  Employment Rights Checker''s developer surface includes authentication and 18 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Employment Rights Checker API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: employmentrightschecker-co-uk-rules
security:
- kind: authentication
  name: Employment Rights Checker Authentication
  slug: employmentrightschecker-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Employment Rights Checker Domain Security
  slug: employmentrightschecker-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Employment Rights Checker Vulnerability Disclosure
  slug: employmentrightschecker-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: employmentrightschecker-co-uk
tags:
- Employment
- Rights
- United Kingdom
- Human Resources
- Government
website: https://employmentrightschecker.co.uk/
---
