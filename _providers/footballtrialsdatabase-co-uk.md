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
- acting_count: 5
  human_in_the_loop: 0
  name: Football Trials Database Agentic Access
  operation_count: 5
  slug: footballtrialsdatabase-co-uk-agentic-access
  summary_line: 5 operations · 5 acting
api_count: 1
apis:
- baseURL: https://footballtrialsdatabase.co.uk
  baseurl_source: declared
  description: enquiry
  name: Football Trials Database Enquiry API
  slug: footballtrialsdatabase-co-uk-enquiry-api
- baseURL: https://footballtrialsdatabase.co.uk
  baseurl_source: declared
  description: checker
  name: Football Trials Database Guide API
  slug: footballtrialsdatabase-co-uk-guide-api
- baseURL: https://footballtrialsdatabase.co.uk
  baseurl_source: declared
  description: The Mcp API from Football Trials Database — 1 operation(s) for mcp.
  name: Football Trials Database MCP API
  slug: footballtrialsdatabase-co-uk-mcp-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/agentic-access/footballtrialsdatabase-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/footballtrialsdatabase-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/rules/footballtrialsdatabase-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/footballtrialsdatabase-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/vocabulary/footballtrialsdatabase-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/footballtrialsdatabase-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://footballtrialsdatabase.co.uk/terms
- group: design
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/errors/footballtrialsdatabase-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/footballtrialsdatabase-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/conformance/footballtrialsdatabase-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/footballtrialsdatabase-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/llms/footballtrialsdatabase-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/footballtrialsdatabase-co-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/mcp/footballtrialsdatabase-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/footballtrialsdatabase-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/mcp/footballtrialsdatabase-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/footballtrialsdatabase-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/well-known/footballtrialsdatabase-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/footballtrialsdatabase-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/well-known/footballtrialsdatabase-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/footballtrialsdatabase-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/hosts/footballtrialsdatabase-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/footballtrialsdatabase-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/vendors/footballtrialsdatabase-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/footballtrialsdatabase-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://footballtrialsdatabase.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://footballtrialsdatabase.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/authentication/footballtrialsdatabase-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/footballtrialsdatabase-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/security/footballtrialsdatabase-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/footballtrialsdatabase-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/footballtrialsdatabase-co-uk/security/footballtrialsdatabase-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/footballtrialsdatabase-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://footballtrialsdatabase.co.uk/
created: '2026-11-08'
description: Football Trials Database provides information on football trial opportunities in the UK, outlining five distinct trial types and offering guidance on how players can navigate the process, assess costs, and ensure safety before paying for participation. The site aims to help players and parents make informed decisions about trial options, understand eligibility, and avoid scams.
image: https://footballtrialsdatabase.co.uk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at footballtrialsdatabase.co.uk.
  name: Football Trials Database MCP Server
  slug: footballtrialsdatabase-co-uk-mcp-yml
modified: '2026-11-09'
name: Football Trials Database
nav: Providers
network: true
overview: 'Football Trials Database publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Enquiry API, Guide API, and MCP API. Tagged areas include football trials, academy recruitment, non‑league clubs, county FA, and paid trial events.


  The Football Trials Database catalog on APIs.io includes 1 Spectral governance ruleset.


  Football Trials Database''s developer surface includes authentication and 19 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Football Trials Database API Rules
  rule_count: 53
  severity_counts:
    error: 43
    hint: 0
    info: 9
    warn: 1
  slug: footballtrialsdatabase-co-uk-rules
screenshot: https://apis.io/screenshots/footballtrialsdatabase-co-uk/footballtrialsdatabase-co-uk-2026-12-08T210403.png
security:
- kind: authentication
  name: Football Trials Database Authentication
  slug: footballtrialsdatabase-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Football Trials Database Domain Security
  slug: footballtrialsdatabase-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Football Trials Database Vulnerability Disclosure
  slug: footballtrialsdatabase-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: footballtrialsdatabase-co-uk-guide-decision-checker
  slug: footballtrialsdatabase-co-uk-guide-decision-checker
  url: https://artifacts.apis.io/footballtrialsdatabase-co-uk/skills/footballtrialsdatabase-co-uk-guide-decision-checker.md
slug: footballtrialsdatabase-co-uk
tags:
- football trials
- academy recruitment
- non‑league clubs
- county FA
- paid trial events
website: https://footballtrialsdatabase.co.uk/
---
