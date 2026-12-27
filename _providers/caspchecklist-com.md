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
- acting_count: 7
  human_in_the_loop: 0
  name: CASP Checklist Agentic Access
  operation_count: 8
  slug: caspchecklist-com-agentic-access
  summary_line: 8 operations · 7 acting
api_count: 1
apis:
- baseURL: https://caspchecklist.com
  baseurl_source: declared
  description: enquiry
  name: CASP Checklist Enquiry API
  slug: caspchecklist-com-enquiry-api
- baseURL: https://caspchecklist.com
  baseurl_source: declared
  description: checker
  name: CASP Checklist Guide API
  slug: caspchecklist-com-guide-api
- baseURL: https://caspchecklist.com
  baseurl_source: declared
  conformant_ops: 0
  description: The mcp API from CASP Checklist — 1 operation(s) for mcp.
  name: CASP Checklist MCP API
  slug: caspchecklist-com-mcp-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/caspchecklist-com/capabilities/caspchecklist-com-capability-edges.yml
  title: CASP Checklist Business Capability Map
  type: CapabilityMap
  url: capabilities/caspchecklist-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/caspchecklist-com/agentic-access/caspchecklist-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/caspchecklist-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/caspchecklist-com/rules/caspchecklist-com-rules.yml
  title: ''
  type: Spectral
  url: rules/caspchecklist-com-rules.yml
- group: design
  href: https://artifacts.apis.io/caspchecklist-com/vocabulary/caspchecklist-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/caspchecklist-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/caspchecklist-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://caspchecklist.com/terms
- group: design
  href: https://artifacts.apis.io/caspchecklist-com/errors/caspchecklist-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/caspchecklist-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/caspchecklist-com/conformance/caspchecklist-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/caspchecklist-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/caspchecklist-com/llms/caspchecklist-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/caspchecklist-com-llms.txt
- group: build
  href: https://artifacts.apis.io/caspchecklist-com/mcp/caspchecklist-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/caspchecklist-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/caspchecklist-com/mcp/caspchecklist-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/caspchecklist-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/caspchecklist-com/well-known/caspchecklist-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/caspchecklist-com-security.txt
- group: agent
  href: https://artifacts.apis.io/caspchecklist-com/well-known/caspchecklist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/caspchecklist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/caspchecklist-com/hosts/caspchecklist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/caspchecklist-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/caspchecklist-com/vendors/caspchecklist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/caspchecklist-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://caspchecklist.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://caspchecklist.com/privacy/
- group: auth
  href: https://artifacts.apis.io/caspchecklist-com/authentication/caspchecklist-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/caspchecklist-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/caspchecklist-com/security/caspchecklist-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/caspchecklist-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/caspchecklist-com/security/caspchecklist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/caspchecklist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://caspchecklist.com/
created: '2026-11-04'
description: CASP Checklist provides a comprehensive authorisation checklist for crypto‑asset service providers (CASPs) under the EU MiCA regulation, detailing capital requirements, service classifications, application documentation, and compliance guidance across multiple EU jurisdictions.
image: https://caspchecklist.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at caspchecklist.com.
  name: CASP Checklist MCP Server
  slug: caspchecklist-com-mcp-yml
modified: '2026-11-09'
name: CASP Checklist
nav: Providers
network: true
overview: 'CASP Checklist publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Enquiry API, Guide API, and MCP API. Tagged areas include Company, Cryptocurrency, EU, MiCA, and Compliance.


  The CASP Checklist catalog on APIs.io includes 1 Spectral governance ruleset.


  CASP Checklist''s developer surface includes authentication and 20 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: CASP Checklist API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: caspchecklist-com-rules
security:
- kind: authentication
  name: CASP Checklist Authentication
  slug: caspchecklist-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: CASP Checklist Domain Security
  slug: caspchecklist-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: CASP Checklist Vulnerability Disclosure
  slug: caspchecklist-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: caspchecklist-com-enquiry-process
  slug: caspchecklist-com-enquiry-process
  url: https://artifacts.apis.io/caspchecklist-com/skills/caspchecklist-com-enquiry-process.md
- name: caspchecklist-com-guide-checker-flow
  slug: caspchecklist-com-guide-checker-flow
  url: https://artifacts.apis.io/caspchecklist-com/skills/caspchecklist-com-guide-checker-flow.md
slug: caspchecklist-com
tags:
- Company
- Cryptocurrency
- EU
- MiCA
- Compliance
website: https://caspchecklist.com/
---
