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
- acting_count: 4
  human_in_the_loop: 0
  name: EPC Upgrade Cost Agentic Access
  operation_count: 5
  slug: epcupgradecost-co-uk-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://epcupgradecost.co.uk
  baseurl_source: declared
  description: enquiry
  name: EPC Upgrade Cost Enquiry API
  slug: epcupgradecost-co-uk-enquiry-api
- baseURL: https://epcupgradecost.co.uk
  baseurl_source: declared
  description: The mcp API from EPC Upgrade Cost — 1 operation(s) for mcp.
  name: EPC Upgrade Cost MCP API
  slug: epcupgradecost-co-uk-mcp-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/epcupgradecost-co-uk/capabilities/epcupgradecost-co-uk-capability-edges.yml
  title: EPC Upgrade Cost Business Capability Map
  type: CapabilityMap
  url: capabilities/epcupgradecost-co-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/epcupgradecost-co-uk/agentic-access/epcupgradecost-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/epcupgradecost-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/epcupgradecost-co-uk/rules/epcupgradecost-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/epcupgradecost-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/epcupgradecost-co-uk/vocabulary/epcupgradecost-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/epcupgradecost-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/epcupgradecost-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://epcupgradecost.co.uk/terms
- group: design
  href: https://artifacts.apis.io/epcupgradecost-co-uk/errors/epcupgradecost-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/epcupgradecost-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/epcupgradecost-co-uk/conformance/epcupgradecost-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epcupgradecost-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/epcupgradecost-co-uk/llms/epcupgradecost-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epcupgradecost-co-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/epcupgradecost-co-uk/mcp/epcupgradecost-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/epcupgradecost-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/epcupgradecost-co-uk/mcp/epcupgradecost-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/epcupgradecost-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/epcupgradecost-co-uk/well-known/epcupgradecost-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/epcupgradecost-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/epcupgradecost-co-uk/well-known/epcupgradecost-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epcupgradecost-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/epcupgradecost-co-uk/hosts/epcupgradecost-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/epcupgradecost-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/epcupgradecost-co-uk/vendors/epcupgradecost-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/epcupgradecost-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://epcupgradecost.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://epcupgradecost.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/epcupgradecost-co-uk/authentication/epcupgradecost-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epcupgradecost-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/epcupgradecost-co-uk/security/epcupgradecost-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/epcupgradecost-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/epcupgradecost-co-uk/security/epcupgradecost-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epcupgradecost-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epcupgradecost.co.uk/
created: '2026-11-06'
description: EPC Upgrade Cost provides a free introductory service offering information on the minimum EPC rating for rentals, cost estimates for upgrades, exemption registers, and upcoming EPC C standards. It aggregates data from government guidance and offers tools for landlords to understand and plan energy efficiency improvements.
image: https://epcupgradecost.co.uk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at epcupgradecost.co.uk.
  name: EPC Upgrade Cost MCP Server
  slug: epcupgradecost-co-uk-mcp-yml
modified: '2026-11-09'
name: EPC Upgrade Cost
nav: Providers
network: true
overview: 'EPC Upgrade Cost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Enquiry API and MCP API. Tagged areas include Company, Energy, Real Estate, Landlords, and United Kingdom.


  The EPC Upgrade Cost catalog on APIs.io includes 1 Spectral governance ruleset.


  EPC Upgrade Cost''s developer surface includes authentication and 20 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: EPC Upgrade Cost API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: epcupgradecost-co-uk-rules
security:
- kind: authentication
  name: EPC Upgrade Cost Authentication
  slug: epcupgradecost-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: EPC Upgrade Cost Domain Security
  slug: epcupgradecost-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: EPC Upgrade Cost Vulnerability Disclosure
  slug: epcupgradecost-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: epcupgradecost-co-uk-enquiry-process
  slug: epcupgradecost-co-uk-enquiry-process
  url: https://artifacts.apis.io/epcupgradecost-co-uk/skills/epcupgradecost-co-uk-enquiry-process.md
slug: epcupgradecost-co-uk
tags:
- Company
- Energy
- Real Estate
- Landlords
- United Kingdom
website: https://epcupgradecost.co.uk/
---
