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
  name: Engine Rebuild Cost Agentic Access
  operation_count: 5
  slug: enginerebuildcost-co-uk-agentic-access
  summary_line: 5 operations · 4 acting
api_count: 1
apis:
- baseURL: https://enginerebuildcost.co.uk
  baseurl_source: declared
  description: enquiry
  name: Engine Rebuild Cost Enquiry API
  slug: enginerebuildcost-co-uk-enquiry-api
- baseURL: https://enginerebuildcost.co.uk
  baseurl_source: declared
  description: The mcp API from Engine Rebuild Cost — 1 operation(s) for mcp.
  name: Engine Rebuild Cost MCP API
  slug: enginerebuildcost-co-uk-mcp-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/capabilities/enginerebuildcost-co-uk-capability-edges.yml
  title: Engine Rebuild Cost Business Capability Map
  type: CapabilityMap
  url: capabilities/enginerebuildcost-co-uk-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/agentic-access/enginerebuildcost-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/enginerebuildcost-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/rules/enginerebuildcost-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/enginerebuildcost-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/vocabulary/enginerebuildcost-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/enginerebuildcost-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://enginerebuildcost.co.uk/terms
- group: design
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/errors/enginerebuildcost-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/enginerebuildcost-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/conformance/enginerebuildcost-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/enginerebuildcost-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/llms/enginerebuildcost-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/enginerebuildcost-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/mcp/enginerebuildcost-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/enginerebuildcost-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/well-known/enginerebuildcost-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/enginerebuildcost-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/well-known/enginerebuildcost-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/enginerebuildcost-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/hosts/enginerebuildcost-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/enginerebuildcost-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/vendors/enginerebuildcost-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/enginerebuildcost-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enginerebuildcost.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enginerebuildcost.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/authentication/enginerebuildcost-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/enginerebuildcost-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/security/enginerebuildcost-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/enginerebuildcost-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/enginerebuildcost-co-uk/security/enginerebuildcost-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enginerebuildcost-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enginerebuildcost.co.uk/
created: '2026-11-06'
description: Engine Rebuild Cost UK provides a free service that connects vehicle owners with engine rebuild specialists, offering transparent cost drivers and detailed quotes. The site explains why honest pricing requires a full engine strip-down, outlines the factors influencing rebuild costs, and compares rebuilds with reconditioned engines. It also offers FAQs, guides, and a data set on cost drivers, helping users understand the complexities of engine rebuild pricing in the UK.
image: https://enginerebuildcost.co.uk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at enginerebuildcost.co.uk.
  name: Engine Rebuild Cost MCP Server
  slug: enginerebuildcost-co-uk-mcp-yml
modified: '2026-11-09'
name: Engine Rebuild Cost
nav: Providers
network: true
overview: 'Engine Rebuild Cost publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Enquiry API and MCP API. Tagged areas include Company, Automotive, Engine, Rebuild, and United Kingdom.


  The Engine Rebuild Cost catalog on APIs.io includes 1 Spectral governance ruleset.


  Engine Rebuild Cost''s developer surface includes authentication and 19 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Engine Rebuild Cost API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: enginerebuildcost-co-uk-rules
security:
- kind: authentication
  name: Engine Rebuild Cost Authentication
  slug: enginerebuildcost-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Engine Rebuild Cost Domain Security
  slug: enginerebuildcost-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Engine Rebuild Cost Vulnerability Disclosure
  slug: enginerebuildcost-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: enquiry
  slug: enginerebuildcost-co-uk-enquiry
  url: https://artifacts.apis.io/enginerebuildcost-co-uk/skills/enginerebuildcost-co-uk-enquiry.md
slug: enginerebuildcost-co-uk
tags:
- Company
- Automotive
- Engine
- Rebuild
- United Kingdom
- Cost
website: https://enginerebuildcost.co.uk/
---
