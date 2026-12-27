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
  name: Eligible By Descent Agentic Access
  operation_count: 8
  slug: eligiblebydescent-com-agentic-access
  summary_line: 8 operations · 7 acting
api_count: 1
apis:
- baseURL: https://eligiblebydescent.com
  baseurl_source: declared
  description: enquiry
  name: Eligible By Descent Enquiry API
  slug: eligiblebydescent-com-enquiry-api
- baseURL: https://eligiblebydescent.com
  baseurl_source: declared
  description: checker
  name: Eligible By Descent Guide API
  slug: eligiblebydescent-com-guide-api
- baseURL: https://eligiblebydescent.com
  baseurl_source: declared
  description: The mcp API from Eligible By Descent — 1 operation(s) for mcp.
  name: Eligible By Descent MCP API
  slug: eligiblebydescent-com-mcp-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/eligiblebydescent-com/capabilities/eligiblebydescent-com-capability-edges.yml
  title: Eligible By Descent Business Capability Map
  type: CapabilityMap
  url: capabilities/eligiblebydescent-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/eligiblebydescent-com/agentic-access/eligiblebydescent-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/eligiblebydescent-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/eligiblebydescent-com/rules/eligiblebydescent-com-rules.yml
  title: ''
  type: Spectral
  url: rules/eligiblebydescent-com-rules.yml
- group: design
  href: https://artifacts.apis.io/eligiblebydescent-com/vocabulary/eligiblebydescent-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eligiblebydescent-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/eligiblebydescent-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://eligiblebydescent.com/terms
- group: design
  href: https://artifacts.apis.io/eligiblebydescent-com/errors/eligiblebydescent-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/eligiblebydescent-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/eligiblebydescent-com/conformance/eligiblebydescent-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eligiblebydescent-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eligiblebydescent-com/llms/eligiblebydescent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eligiblebydescent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/eligiblebydescent-com/mcp/eligiblebydescent-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eligiblebydescent-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/eligiblebydescent-com/well-known/eligiblebydescent-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/eligiblebydescent-com-security.txt
- group: agent
  href: https://artifacts.apis.io/eligiblebydescent-com/well-known/eligiblebydescent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eligiblebydescent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/eligiblebydescent-com/hosts/eligiblebydescent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eligiblebydescent-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/eligiblebydescent-com/vendors/eligiblebydescent-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eligiblebydescent-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eligiblebydescent-com/authentication/eligiblebydescent-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eligiblebydescent-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/eligiblebydescent-com/security/eligiblebydescent-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/eligiblebydescent-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/eligiblebydescent-com/security/eligiblebydescent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eligiblebydescent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eligiblebydescent.com/
- group: operate
  title: ''
  type: Support
  url: https://eligiblebydescent.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eligiblebydescent.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eligiblebydescent.com/terms/
created: '2026-11-06'
description: Eligible By Descent provides comprehensive guidance and tools for individuals seeking Portuguese citizenship by descent. The site offers detailed guides on routes through a parent or grandparent, evidence checklists, fee and timeline datasets, and personalized assistance without requiring user accounts. It aims to simplify the complex Portuguese nationality application process by presenting official routes, required documentation, and practical advice, helping users identify the correct descent pathway for their family history.
image: https://eligiblebydescent.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at eligiblebydescent.com.
  name: Eligible By Descent MCP Server
  slug: eligiblebydescent-com-mcp-yml
modified: '2026-11-09'
name: Eligible By Descent
nav: Providers
network: true
overview: 'Eligible By Descent publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Enquiry API, Guide API, and MCP API. Tagged areas include Company, Citizenship, Portugal, Descent, and Guidance.


  The Eligible By Descent catalog on APIs.io includes 1 Spectral governance ruleset.


  Eligible By Descent''s developer surface includes authentication, support, and 19 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Eligible By Descent API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: eligiblebydescent-com-rules
security:
- kind: authentication
  name: Eligible By Descent Authentication
  slug: eligiblebydescent-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Eligible By Descent Domain Security
  slug: eligiblebydescent-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Eligible By Descent Vulnerability Disclosure
  slug: eligiblebydescent-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: eligiblebydescent-com-mcp-skill
  slug: eligiblebydescent-com-mcp-skill
  url: https://artifacts.apis.io/eligiblebydescent-com/skills/eligiblebydescent-com-mcp-skill.md
slug: eligiblebydescent-com
tags:
- Company
- Citizenship
- Portugal
- Descent
- Guidance
website: https://eligiblebydescent.com/
---
