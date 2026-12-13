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
- acting_count: 1
  human_in_the_loop: 0
  name: Dsarvo Agentic Access
  operation_count: 1
  slug: dsarvo-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Dataset API providing privacy compliance data via MCP tools.
  name: Dsarvo API
  slug: dsarvo-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/dsarvo-com/agentic-access/dsarvo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dsarvo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dsarvo-com/plans/dsarvo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dsarvo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dsarvo-com/rules/dsarvo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dsarvo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dsarvo-com/vocabulary/dsarvo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dsarvo-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://dsarvo.com/terms
- group: design
  href: https://artifacts.apis.io/dsarvo-com/errors/dsarvo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dsarvo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dsarvo-com/conformance/dsarvo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dsarvo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dsarvo-com/llms/dsarvo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dsarvo-com-llms.txt
- group: build
  href: https://artifacts.apis.io/dsarvo-com/mcp/dsarvo-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dsarvo-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dsarvo-com/mcp/dsarvo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dsarvo-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/dsarvo-com/well-known/dsarvo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dsarvo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/dsarvo-com/well-known/dsarvo-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/dsarvo-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/dsarvo-com/well-known/dsarvo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dsarvo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dsarvo-com/hosts/dsarvo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dsarvo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dsarvo-com/vendors/dsarvo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dsarvo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dsarvo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://dsarvo.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dsarvo.com/privacy/
- group: auth
  href: https://artifacts.apis.io/dsarvo-com/authentication/dsarvo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dsarvo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dsarvo-com/security/dsarvo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/dsarvo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/dsarvo-com/security/dsarvo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dsarvo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dsarvo.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://dsarvo.com/pricing/
- group: operate
  title: ''
  type: Contact
  url: https://dsarvo.com/contact/
created: '2026-11-06'
description: Dsarvo provides software solutions for small companies, offering free builders to size privacy paperwork. Their platform helps firms generate disclosures, manage vendor agreements, and ensure compliance with privacy regulations. The site showcases sample firms with multiple disclosures and vendor contracts, emphasizing ease of use and comprehensive privacy management tools.
image: https://dsarvo.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at dsarvo.com.
  name: Dsarvo MCP Server
  slug: dsarvo-com-mcp-yml
modified: '2026-11-09'
name: Dsarvo
nav: Providers
network: true
overview: 'Dsarvo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Privacy, Compliance, Software, and Small Business.


  The Dsarvo catalog on APIs.io includes 1 Spectral governance ruleset.


  Dsarvo''s developer surface includes support, authentication, pricing, and 21 more developer resources.'
plans:
- name: Dsarvo Plans Pricing
  plan_count: 2
  slug: dsarvo-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Dsarvo API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: dsarvo-com-rules
security:
- kind: authentication
  name: Dsarvo Authentication
  slug: dsarvo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Dsarvo Domain Security
  slug: dsarvo-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Dsarvo Vulnerability Disclosure
  slug: dsarvo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: dsarvo-com
tags:
- Company
- Privacy
- Compliance
- Software
- Small Business
website: https://dsarvo.com/
---
