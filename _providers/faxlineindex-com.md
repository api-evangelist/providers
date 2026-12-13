---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
api_count: 1
apis:
- description: Dataset and enquiry API for fax pricing information.
  name: Fax Line Index API
  slug: fax-line-index-api
- baseURL: https://faxlineindex.com
  baseurl_source: declared
  description: 'Fax Line Index (https://faxlineindex.com/): the site''s own MCP server, served from its domain. Fax Line Index: the median printed entry price per month, read from verified vendor pricing pages (Septem'
  name: Fax Line Index API API
  slug: fax-line-index-api-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/faxlineindex-com/rules/faxlineindex-com-rules.yml
  title: ''
  type: Spectral
  url: rules/faxlineindex-com-rules.yml
- group: design
  href: https://artifacts.apis.io/faxlineindex-com/vocabulary/faxlineindex-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/faxlineindex-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/faxlineindex-com/conformance/faxlineindex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/faxlineindex-com-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://faxlineindex.com/terms
- group: design
  href: https://artifacts.apis.io/faxlineindex-com/errors/faxlineindex-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/faxlineindex-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/faxlineindex-com/llms/faxlineindex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faxlineindex-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/faxlineindex-com/mcp/faxlineindex-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/faxlineindex-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/faxlineindex-com/well-known/faxlineindex-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/faxlineindex-com-security.txt
- group: agent
  href: https://artifacts.apis.io/faxlineindex-com/well-known/faxlineindex-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faxlineindex-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/faxlineindex-com/hosts/faxlineindex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faxlineindex-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/faxlineindex-com/vendors/faxlineindex-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faxlineindex-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faxlineindex.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faxlineindex.com/privacy/
- group: auth
  href: https://artifacts.apis.io/faxlineindex-com/security/faxlineindex-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faxlineindex-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faxlineindex-com/security/faxlineindex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faxlineindex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faxlineindex.com/
created: '2026-11-08'
description: Fax Line Index aggregates and verifies HIPAA‑compliant pricing information for online fax services. It lists prices from nine providers, includes page counts and overage fees, and presents median pricing of $12 per month. The site aims to help businesses choose secure fax solutions while ensuring compliance with healthcare data regulations.
image: https://faxlineindex.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at faxlineindex.com.
  name: Fax Line Index MCP Server
  slug: faxlineindex-com-mcp-yml
modified: '2026-11-09'
name: Fax Line Index
nav: Providers
network: true
overview: 'Fax Line Index publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Fax, HIPAA, Pricing, Comparison, and Online Fax.


  The Fax Line Index catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Fax Line Index API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 6
  slug: faxlineindex-com-rules
security:
- kind: domain-security
  name: Fax Line Index Domain Security
  slug: faxlineindex-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Fax Line Index Vulnerability Disclosure
  slug: faxlineindex-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: faxlineindex-com
tags:
- Fax
- HIPAA
- Pricing
- Comparison
- Online Fax
website: https://faxlineindex.com/
---
