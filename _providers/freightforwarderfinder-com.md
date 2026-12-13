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
  name: Freight Forwarder Finder Agentic Access
  operation_count: 1
  slug: freightforwarderfinder-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Freight Forwarder Finder API provides tools for comparing freight forwarders and submitting enquiries.
  name: Freight Forwarder Finder API
  slug: freight-forwarder-finder-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/freightforwarderfinder-com/agentic-access/freightforwarderfinder-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freightforwarderfinder-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/freightforwarderfinder-com/rules/freightforwarderfinder-com-rules.yml
  title: ''
  type: Spectral
  url: rules/freightforwarderfinder-com-rules.yml
- group: design
  href: https://artifacts.apis.io/freightforwarderfinder-com/vocabulary/freightforwarderfinder-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freightforwarderfinder-com-vocabulary.yml
- group: auth
  title: ''
  type: Security
  url: https://freightforwarderfinder.com/terms
- group: design
  href: https://artifacts.apis.io/freightforwarderfinder-com/errors/freightforwarderfinder-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freightforwarderfinder-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freightforwarderfinder-com/conformance/freightforwarderfinder-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freightforwarderfinder-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freightforwarderfinder-com/llms/freightforwarderfinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freightforwarderfinder-com-llms.txt
- group: build
  href: https://artifacts.apis.io/freightforwarderfinder-com/mcp/freightforwarderfinder-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/freightforwarderfinder-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/freightforwarderfinder-com/mcp/freightforwarderfinder-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freightforwarderfinder-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/freightforwarderfinder-com/well-known/freightforwarderfinder-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/freightforwarderfinder-com-security.txt
- group: agent
  href: https://artifacts.apis.io/freightforwarderfinder-com/well-known/freightforwarderfinder-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freightforwarderfinder-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/freightforwarderfinder-com/hosts/freightforwarderfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/freightforwarderfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/freightforwarderfinder-com/vendors/freightforwarderfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/freightforwarderfinder-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/freightforwarderfinder-com/authentication/freightforwarderfinder-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freightforwarderfinder-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/freightforwarderfinder-com/security/freightforwarderfinder-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freightforwarderfinder-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freightforwarderfinder-com/security/freightforwarderfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freightforwarderfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freightforwarderfinder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://freightforwarderfinder.com/about/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freightforwarderfinder.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freightforwarderfinder.com/privacy/
- group: operate
  title: ''
  type: Contact
  url: https://freightforwarderfinder.com/contact/
created: '2026-11-08'
description: Freight Forwarder Finder provides comprehensive guidance for selecting and verifying freight forwarders in Australia. The site offers detailed information on licensing, cost breakdowns, regulatory compliance, and practical advice for importers, helping users navigate the complexities of international shipping and avoid common pitfalls. It serves as an educational resource rather than a commercial service, aiming to empower businesses with transparent, up-to-date freight forwarding knowledge.
image: https://freightforwarderfinder.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at freightforwarderfinder.com.
  name: Freight Forwarder Finder MCP Server
  slug: freightforwarderfinder-com-mcp-yml
modified: '2026-11-09'
name: Freight Forwarder Finder
nav: Providers
network: true
overview: 'Freight Forwarder Finder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Freight, Shipping, Logistics, and Australia.


  The Freight Forwarder Finder catalog on APIs.io includes 1 Spectral governance ruleset.


  Freight Forwarder Finder''s developer surface includes authentication, documentation, and 19 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Freight Forwarder Finder API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: freightforwarderfinder-com-rules
screenshot: https://apis.io/screenshots/freightforwarderfinder-com/freightforwarderfinder-com-2026-12-08T210817.png
security:
- kind: authentication
  name: Freight Forwarder Finder Authentication
  slug: freightforwarderfinder-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Freight Forwarder Finder Domain Security
  slug: freightforwarderfinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Freight Forwarder Finder Vulnerability Disclosure
  slug: freightforwarderfinder-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: freightforwarderfinder-com
tags:
- Company
- Freight
- Shipping
- Logistics
- Australia
- Education
website: https://freightforwarderfinder.com/
---
