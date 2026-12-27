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
- acting_count: 10
  human_in_the_loop: 0
  name: FlightDelayHQ Agentic Access
  operation_count: 12
  slug: flightdelayhq-com-agentic-access
  summary_line: 12 operations · 10 acting
api_count: 1
apis:
- baseURL: https://flightdelayhq.com
  baseurl_source: declared
  description: dataset
  name: FlightDelayHQ Dataset API
  slug: flightdelayhq-com-dataset-api
- baseURL: https://flightdelayhq.com
  baseurl_source: declared
  description: enquiry
  name: FlightDelayHQ Enquiry API
  slug: flightdelayhq-com-enquiry-api
- baseURL: https://flightdelayhq.com
  baseurl_source: declared
  description: The mcp API from FlightDelayHQ — 1 operation(s) for mcp.
  name: FlightDelayHQ MCP API
  slug: flightdelayhq-com-mcp-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/flightdelayhq-com/capabilities/flightdelayhq-com-capability-edges.yml
  title: FlightDelayHQ Business Capability Map
  type: CapabilityMap
  url: capabilities/flightdelayhq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/flightdelayhq-com/agentic-access/flightdelayhq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/flightdelayhq-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/flightdelayhq-com/rules/flightdelayhq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/flightdelayhq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/flightdelayhq-com/vocabulary/flightdelayhq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/flightdelayhq-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/flightdelayhq-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://flightdelayhq.com/terms
- group: design
  href: https://artifacts.apis.io/flightdelayhq-com/errors/flightdelayhq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/flightdelayhq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/flightdelayhq-com/conformance/flightdelayhq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/flightdelayhq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/flightdelayhq-com/llms/flightdelayhq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flightdelayhq-com-llms.txt
- group: build
  href: https://artifacts.apis.io/flightdelayhq-com/mcp/flightdelayhq-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/flightdelayhq-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/flightdelayhq-com/mcp/flightdelayhq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/flightdelayhq-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/flightdelayhq-com/well-known/flightdelayhq-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/flightdelayhq-com-security.txt
- group: agent
  href: https://artifacts.apis.io/flightdelayhq-com/well-known/flightdelayhq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/flightdelayhq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/flightdelayhq-com/hosts/flightdelayhq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flightdelayhq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/flightdelayhq-com/vendors/flightdelayhq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flightdelayhq-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flightdelayhq.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flightdelayhq.com/privacy/
- group: auth
  href: https://artifacts.apis.io/flightdelayhq-com/authentication/flightdelayhq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/flightdelayhq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/flightdelayhq-com/security/flightdelayhq-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/flightdelayhq-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/flightdelayhq-com/security/flightdelayhq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flightdelayhq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://flightdelayhq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://flightdelayhq.com/rights/
created: '2026-11-08'
description: FlightDelayHQ provides up-to-date information on flight delay compensation under UK261 and US regulations. It offers a searchable database of rights for delayed, cancelled or overbooked flights, quoting the exact legal text and the date it was read. The service aims to help passengers understand what compensation they are entitled to and how to claim it.
image: https://flightdelayhq.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at flightdelayhq.com.
  name: FlightDelayHQ MCP Server
  slug: flightdelayhq-com-mcp-yml
modified: '2026-11-09'
name: FlightDelayHQ
nav: Providers
network: true
overview: 'FlightDelayHQ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Dataset API, Enquiry API, and MCP API. Tagged areas include Aviation, Compensation, Legal, Travel, and Data.


  The FlightDelayHQ catalog on APIs.io includes 1 Spectral governance ruleset.


  FlightDelayHQ''s developer surface includes authentication, documentation, and 20 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: FlightDelayHQ API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 6
  slug: flightdelayhq-com-rules
screenshot: https://apis.io/screenshots/flightdelayhq-com/flightdelayhq-com-2026-12-08T205914.png
security:
- kind: authentication
  name: FlightDelayHQ Authentication
  slug: flightdelayhq-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: FlightDelayHQ Domain Security
  slug: flightdelayhq-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: FlightDelayHQ Vulnerability Disclosure
  slug: flightdelayhq-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: dataset
  slug: flightdelayhq-com-dataset
  url: https://artifacts.apis.io/flightdelayhq-com/skills/flightdelayhq-com-dataset.md
slug: flightdelayhq-com
tags:
- Aviation
- Compensation
- Legal
- Travel
- Data
website: https://flightdelayhq.com/
---
