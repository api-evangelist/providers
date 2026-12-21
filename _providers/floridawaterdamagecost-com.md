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
- description: Provides enquiry tools for water damage restoration cost estimates in Florida.
  name: Florida Water Damage Cost API
  slug: florida-water-damage-cost-api
- baseURL: https://floridawaterdamagecost.com
  baseurl_source: declared
  description: 'Florida Water Damage Cost (https://floridawaterdamagecost.com/): the site''s own MCP server, served from its domain. Why no water damage restoration price sheet exists in Florida: what changes the pric'
  name: Florida Water Damage Cost API API
  slug: florida-water-damage-cost-api-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/floridawaterdamagecost-com/rules/floridawaterdamagecost-com-rules.yml
  title: ''
  type: Spectral
  url: rules/floridawaterdamagecost-com-rules.yml
- group: design
  href: https://artifacts.apis.io/floridawaterdamagecost-com/vocabulary/floridawaterdamagecost-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/floridawaterdamagecost-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/floridawaterdamagecost-com/conformance/floridawaterdamagecost-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/floridawaterdamagecost-com-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://floridawaterdamagecost.com/terms
- group: design
  href: https://artifacts.apis.io/floridawaterdamagecost-com/errors/floridawaterdamagecost-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/floridawaterdamagecost-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/floridawaterdamagecost-com/llms/floridawaterdamagecost-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/floridawaterdamagecost-com-llms.txt
- group: build
  href: https://artifacts.apis.io/floridawaterdamagecost-com/mcp/floridawaterdamagecost-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/floridawaterdamagecost-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/floridawaterdamagecost-com/mcp/floridawaterdamagecost-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/floridawaterdamagecost-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/floridawaterdamagecost-com/well-known/floridawaterdamagecost-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/floridawaterdamagecost-com-security.txt
- group: agent
  href: https://artifacts.apis.io/floridawaterdamagecost-com/well-known/floridawaterdamagecost-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/floridawaterdamagecost-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/floridawaterdamagecost-com/hosts/floridawaterdamagecost-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/floridawaterdamagecost-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/floridawaterdamagecost-com/vendors/floridawaterdamagecost-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/floridawaterdamagecost-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://floridawaterdamagecost.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://floridawaterdamagecost.com/privacy/
- group: auth
  href: https://artifacts.apis.io/floridawaterdamagecost-com/security/floridawaterdamagecost-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/floridawaterdamagecost-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/floridawaterdamagecost-com/security/floridawaterdamagecost-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/floridawaterdamagecost-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://floridawaterdamagecost.com/
created: '2026-11-08'
description: Florida Water Damage Cost provides information and tools to estimate water damage restoration costs in Florida. It explains why no standard price sheet exists, outlines factors affecting costs, offers free quotes from local restoration companies, and details insurance coverage, flood policy, and legal claim timelines.
image: https://floridawaterdamagecost.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at floridawaterdamagecost.com.
  name: Florida Water Damage Cost MCP Server
  slug: floridawaterdamagecost-com-mcp-yml
modified: '2026-11-09'
name: Florida Water Damage Cost
nav: Providers
network: true
overview: 'Florida Water Damage Cost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Water Damage, Insurance, Florida, and Restoration.


  The Florida Water Damage Cost catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Florida Water Damage Cost API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: floridawaterdamagecost-com-rules
screenshot: https://apis.io/screenshots/floridawaterdamagecost-com/floridawaterdamagecost-com-2026-12-08T210024.png
security:
- kind: domain-security
  name: Florida Water Damage Cost Domain Security
  slug: floridawaterdamagecost-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Florida Water Damage Cost Vulnerability Disclosure
  slug: floridawaterdamagecost-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: floridawaterdamagecost-com
tags:
- Company
- Water Damage
- Insurance
- Florida
- Restoration
website: https://floridawaterdamagecost.com/
---
