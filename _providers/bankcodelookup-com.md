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
  name: Bank Code Lookup Agentic Access
  operation_count: 12
  slug: bankcodelookup-com-agentic-access
  summary_line: 12 operations · 10 acting
api_count: 1
apis:
- baseURL: https://bankcodelookup.com
  baseurl_source: declared
  description: dataset
  name: Bank Code Lookup Dataset API
  slug: bankcodelookup-com-dataset-api
- baseURL: https://bankcodelookup.com
  baseurl_source: declared
  description: enquiry
  name: Bank Code Lookup Enquiry API
  slug: bankcodelookup-com-enquiry-api
- baseURL: https://bankcodelookup.com
  baseurl_source: declared
  conformant_ops: 0
  description: The mcp API from Bank Code Lookup — 1 operation(s) for mcp.
  name: Bank Code Lookup MCP API
  slug: bankcodelookup-com-mcp-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/bankcodelookup-com/capabilities/bankcodelookup-com-capability-edges.yml
  title: Bank Code Lookup Business Capability Map
  type: CapabilityMap
  url: capabilities/bankcodelookup-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bankcodelookup-com/agentic-access/bankcodelookup-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bankcodelookup-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/bankcodelookup-com/rules/bankcodelookup-com-rules.yml
  title: ''
  type: Spectral
  url: rules/bankcodelookup-com-rules.yml
- group: design
  href: https://artifacts.apis.io/bankcodelookup-com/vocabulary/bankcodelookup-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bankcodelookup-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bankcodelookup-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://bankcodelookup.com/terms
- group: design
  href: https://artifacts.apis.io/bankcodelookup-com/errors/bankcodelookup-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bankcodelookup-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bankcodelookup-com/conformance/bankcodelookup-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bankcodelookup-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bankcodelookup-com/llms/bankcodelookup-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bankcodelookup-com-llms.txt
- group: build
  href: https://artifacts.apis.io/bankcodelookup-com/mcp/bankcodelookup-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bankcodelookup-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bankcodelookup-com/mcp/bankcodelookup-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bankcodelookup-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bankcodelookup-com/well-known/bankcodelookup-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bankcodelookup-com-security.txt
- group: agent
  href: https://artifacts.apis.io/bankcodelookup-com/well-known/bankcodelookup-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bankcodelookup-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bankcodelookup-com/hosts/bankcodelookup-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bankcodelookup-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bankcodelookup-com/vendors/bankcodelookup-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bankcodelookup-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bankcodelookup-com/authentication/bankcodelookup-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bankcodelookup-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/bankcodelookup-com/security/bankcodelookup-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bankcodelookup-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bankcodelookup-com/security/bankcodelookup-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankcodelookup-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bankcodelookup.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://bankcodelookup.com/what-is-a-sort-code/
- group: operate
  title: ''
  type: Support
  url: https://bankcodelookup.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bankcodelookup.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bankcodelookup.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/bankcodelookup-com/terms/bankcodelookup-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bankcodelookup-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bankcodelookup-com/privacy/bankcodelookup-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bankcodelookup-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/bankcodelookup-com/data-license/bankcodelookup-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bankcodelookup-com-data-license.yml
created: '2026-11-02'
description: Bank Code Lookup provides UK and US bank identifiers read directly from banks' own published pages. Covering 14 banks, it offers sort codes, SWIFT/BIC codes, IBAN formats and ABA routing numbers, each quoted verbatim with source and date. The service lets users look up codes, verify account numbers, and access detailed guides on bank identification.
image: https://bankcodelookup.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at bankcodelookup.com.
  name: Bank Code Lookup MCP Server
  slug: bankcodelookup-com-mcp-yml
modified: '2026-11-09'
name: Bank Code Lookup
nav: Providers
network: true
overview: 'Bank Code Lookup publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Dataset API, Enquiry API, and MCP API. Tagged areas include Banking, Finance, Lookup, and Codes.


  The Bank Code Lookup catalog on APIs.io includes 1 Spectral governance ruleset.


  Bank Code Lookup''s developer surface includes authentication, getting-started guide, support, and 23 more developer resources.'
random_paper: 13
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Bank Code Lookup API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 6
  slug: bankcodelookup-com-rules
security:
- kind: authentication
  name: Bank Code Lookup Authentication
  slug: bankcodelookup-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bank Code Lookup Domain Security
  slug: bankcodelookup-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Bank Code Lookup Vulnerability Disclosure
  slug: bankcodelookup-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: dataset-search
  slug: bankcodelookup-com-dataset-search-skill
  url: https://artifacts.apis.io/bankcodelookup-com/skills/bankcodelookup-com-dataset-search-skill.md
slug: bankcodelookup-com
tags:
- Banking
- Finance
- Lookup
- Codes
website: https://bankcodelookup.com/
---
