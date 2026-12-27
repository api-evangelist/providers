---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Calibvo Agentic Access
  operation_count: 9
  slug: calibvo-com-agentic-access
  summary_line: 9 operations · 7 acting
api_count: 1
apis:
- baseURL: https://calibvo.com
  baseurl_source: declared
  description: dataset
  name: Calibvo Dataset API
  slug: calibvo-com-dataset-api
- baseURL: https://calibvo.com
  baseurl_source: declared
  conformant_ops: 0
  description: The mcp API from Calibvo — 1 operation(s) for mcp.
  name: Calibvo MCP API
  slug: calibvo-com-mcp-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/calibvo-com/capabilities/calibvo-com-capability-edges.yml
  title: Calibvo Business Capability Map
  type: CapabilityMap
  url: capabilities/calibvo-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/calibvo-com/agentic-access/calibvo-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/calibvo-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/calibvo-com/plans/calibvo-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/calibvo-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/calibvo-com/rules/calibvo-com-rules.yml
  title: ''
  type: Spectral
  url: rules/calibvo-com-rules.yml
- group: design
  href: https://artifacts.apis.io/calibvo-com/vocabulary/calibvo-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/calibvo-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/calibvo-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://calibvo.com/terms
- group: design
  href: https://artifacts.apis.io/calibvo-com/errors/calibvo-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/calibvo-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/calibvo-com/conformance/calibvo-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/calibvo-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/calibvo-com/llms/calibvo-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/calibvo-com-llms.txt
- group: build
  href: https://artifacts.apis.io/calibvo-com/mcp/calibvo-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/calibvo-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/calibvo-com/mcp/calibvo-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/calibvo-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/calibvo-com/well-known/calibvo-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/calibvo-com-security.txt
- group: auth
  href: https://artifacts.apis.io/calibvo-com/well-known/calibvo-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/calibvo-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/calibvo-com/well-known/calibvo-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/calibvo-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/calibvo-com/hosts/calibvo-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/calibvo-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/calibvo-com/vendors/calibvo-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/calibvo-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://calibvo.com/terms/
- group: operate
  title: ''
  type: Support
  url: https://calibvo.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://calibvo.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://calibvo.com/pricing/
- group: auth
  href: https://artifacts.apis.io/calibvo-com/authentication/calibvo-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/calibvo-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/calibvo-com/security/calibvo-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/calibvo-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/calibvo-com/security/calibvo-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/calibvo-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://calibvo.com/
- group: commercial
  href: https://artifacts.apis.io/calibvo-com/terms/calibvo-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/calibvo-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/calibvo-com/privacy/calibvo-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/calibvo-com-privacy-policy.yml
created: '2026-11-03'
description: Calibvo provides free AI‑powered literature review worksheets and tools to help researchers organize, extract, and synthesize data from academic papers. The site offers two worksheets, a matrix for extraction, and software that automates parts of the review process, aiming to make systematic reviews more transparent and reproducible. Founded in September 2026, Calibvo focuses on open‑science resources and supports users with contact support and documentation.
image: https://calibvo.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at calibvo.com.
  name: Calibvo MCP Server
  slug: calibvo-com-mcp-yml
modified: '2026-11-09'
name: Calibvo
nav: Providers
network: true
overview: 'Calibvo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Dataset API and MCP API. Tagged areas include Artificial Intelligence, Literature Review, Open Science, Tools, and Education.


  The Calibvo catalog on APIs.io includes 1 Spectral governance ruleset.


  Calibvo''s developer surface includes support, pricing, authentication, and 24 more developer resources.'
plans:
- name: Calibvo Plans Pricing
  plan_count: 2
  slug: calibvo-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Calibvo API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: calibvo-com-rules
screenshot: https://apis.io/screenshots/calibvo-com/calibvo-com-2026-12-08T195211.png
security:
- kind: authentication
  name: Calibvo Authentication
  slug: calibvo-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Calibvo Domain Security
  slug: calibvo-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Calibvo Vulnerability Disclosure
  slug: calibvo-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: dataset
  slug: calibvo-com-dataset
  url: https://artifacts.apis.io/calibvo-com/skills/calibvo-com-dataset.md
slug: calibvo-com
tags:
- Artificial Intelligence
- Literature Review
- Open Science
- Tools
- Education
website: https://calibvo.com/
---
