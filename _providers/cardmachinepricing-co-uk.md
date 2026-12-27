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
- acting_count: 1
  human_in_the_loop: 0
  name: cardmachinepricing-co-uk Agentic Access
  operation_count: 1
  slug: cardmachinepricing-co-uk-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- description: Provides the latest printed in‑person transaction rates for UK card‑machine providers.
  name: Card Machine Pricing API
  slug: pricing-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/agentic-access/cardmachinepricing-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cardmachinepricing-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/rules/cardmachinepricing-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/cardmachinepricing-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/vocabulary/cardmachinepricing-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cardmachinepricing-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://cardmachinepricing.co.uk/terms
- group: auth
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/authentication/cardmachinepricing-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cardmachinepricing-co-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/errors/cardmachinepricing-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cardmachinepricing-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/conformance/cardmachinepricing-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cardmachinepricing-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/llms/cardmachinepricing-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cardmachinepricing-co-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/mcp/cardmachinepricing-co-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/cardmachinepricing-co-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/mcp/cardmachinepricing-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cardmachinepricing-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/well-known/cardmachinepricing-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cardmachinepricing-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/well-known/cardmachinepricing-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cardmachinepricing-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/hosts/cardmachinepricing-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cardmachinepricing-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/vendors/cardmachinepricing-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cardmachinepricing-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/security/cardmachinepricing-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/cardmachinepricing-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/security/cardmachinepricing-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cardmachinepricing-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cardmachinepricing.co.uk/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cardmachinepricing.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cardmachinepricing.co.uk/privacy/
- group: operate
  title: ''
  type: Support
  url: mailto:quotes@cardmachinepricing.co.uk
- group: other
  href: https://artifacts.apis.io/cardmachinepricing-co-uk/privacy/cardmachinepricing-co-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cardmachinepricing-co-uk-privacy-policy.yml
created: '2026-10-29'
description: Card Machine Pricing aggregates the in‑person transaction rates that UK card‑machine providers publish on their own websites. By regularly scraping each provider’s pricing page, the service records the quoted rate together with the date it was read, offering a transparent, up‑to‑date comparison of merchant‑card‑machine costs across the UK market. The data is provided via a public API that returns the provider name, the printed rate, the source URL and the read date, enabling developers to build pricing dashboards, cost‑analysis tools, or integrate the information into fintech applications.
image: https://cardmachinepricing.co.uk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at cardmachinepricing.co.uk.
  name: cardmachinepricing-co-uk MCP Server
  slug: cardmachinepricing-co-uk-mcp-yml
modified: '2026-11-09'
name: cardmachinepricing-co-uk
nav: Providers
network: true
overview: 'cardmachinepricing-co-uk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Pricing, United Kingdom, and Card Machines.


  The cardmachinepricing-co-uk catalog on APIs.io includes 1 Spectral governance ruleset.


  cardmachinepricing-co-uk''s developer surface includes authentication, support, and 20 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: cardmachinepricing-co-uk API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: cardmachinepricing-co-uk-rules
screenshot: https://apis.io/screenshots/cardmachinepricing-co-uk/cardmachinepricing-co-uk-2026-11-03T123317.png
security:
- kind: authentication
  name: cardmachinepricing-co-uk Authentication
  slug: cardmachinepricing-co-uk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: cardmachinepricing-co-uk Domain Security
  slug: cardmachinepricing-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: cardmachinepricing-co-uk Vulnerability Disclosure
  slug: cardmachinepricing-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: dataset-skill
  slug: cardmachinepricing-co-uk-dataset-skill
  url: https://artifacts.apis.io/cardmachinepricing-co-uk/skills/cardmachinepricing-co-uk-dataset-skill.md
- name: enquiry-skill
  slug: cardmachinepricing-co-uk-enquiry-skill
  url: https://artifacts.apis.io/cardmachinepricing-co-uk/skills/cardmachinepricing-co-uk-enquiry-skill.md
slug: cardmachinepricing-co-uk
tags:
- Company
- Finance
- Pricing
- United Kingdom
- Card Machines
website: https://cardmachinepricing.co.uk/
---
