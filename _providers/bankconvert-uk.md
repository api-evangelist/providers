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
api_count: 1
apis:
- description: A bank statement converter is the fallback, not the first answer. Six routes to machine-readable transactions compared on accuracy, coverage and where the file goes.
  name: Bank Convert API
  slug: bankconvert-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/bankconvert-uk/rules/bankconvert-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/bankconvert-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/bankconvert-uk/errors/bankconvert-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bankconvert-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bankconvert-uk/vocabulary/bankconvert-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bankconvert-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bankconvert-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://bankconvert.uk/terms
- group: auth
  href: https://artifacts.apis.io/bankconvert-uk/authentication/bankconvert-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bankconvert-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/bankconvert-uk/conformance/bankconvert-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bankconvert-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bankconvert-uk/llms/bankconvert-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bankconvert-uk-llms.txt
- group: build
  href: https://artifacts.apis.io/bankconvert-uk/mcp/bankconvert-uk-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bankconvert-uk-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bankconvert-uk/mcp/bankconvert-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bankconvert-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/bankconvert-uk/well-known/bankconvert-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bankconvert-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/bankconvert-uk/well-known/bankconvert-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bankconvert-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/bankconvert-uk/hosts/bankconvert-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bankconvert-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/bankconvert-uk/vendors/bankconvert-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bankconvert-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bankconvert-uk/security/bankconvert-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bankconvert-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bankconvert-uk/security/bankconvert-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bankconvert-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bankconvert.uk/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bankconvert.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bankconvert.uk/privacy/
- group: operate
  title: ''
  type: Support
  url: https://bankconvert.uk/contact/
- group: company
  title: ''
  type: About
  url: https://bankconvert.uk/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://bankconvert.uk/datasets/converter-pricing-index/
- group: commercial
  href: https://artifacts.apis.io/bankconvert-uk/terms/bankconvert-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bankconvert-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bankconvert-uk/privacy/bankconvert-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bankconvert-uk-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/bankconvert-uk/data-license/bankconvert-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bankconvert-uk-data-license.yml
created: '2026-11-02'
description: Bank Convert provides a UK‑focused bank statement conversion service that transforms PDF, CSV or OFX statements into structured transaction data. The site explains six conversion routes, compares accuracy, coverage and data handling, and offers guidance on safety, GDPR compliance and open‑banking alternatives. It includes pricing information, terms of service, privacy policy and contact support.
image: https://bankconvert.uk/icon-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at bankconvert.uk.
  name: Bank Convert MCP Server
  slug: bankconvert-uk-mcp-yml
modified: '2026-11-09'
name: Bank Convert
nav: Providers
network: true
overview: 'Bank Convert publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Banking, Data Conversion, United Kingdom, and Open Banking.


  The Bank Convert catalog on APIs.io includes 1 Spectral governance ruleset.


  Bank Convert''s developer surface includes authentication, support, pricing, and 22 more developer resources.'
plans:
- name: Bank Convert Plans Pricing
  plan_count: 0
  slug: bankconvert-uk-plans-pricing
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Bank Convert API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: bankconvert-uk-rules
security:
- kind: authentication
  name: Bank Convert Authentication
  slug: bankconvert-uk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Bank Convert Domain Security
  slug: bankconvert-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Bank Convert Vulnerability Disclosure
  slug: bankconvert-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 6
skills:
- name: compare-criteria
  slug: bankconvert-uk-compare_criteria
  url: https://artifacts.apis.io/bankconvert-uk/skills/bankconvert-uk-compare_criteria.md
- name: compare-options
  slug: bankconvert-uk-compare_options
  url: https://artifacts.apis.io/bankconvert-uk/skills/bankconvert-uk-compare_options.md
- name: compare-table
  slug: bankconvert-uk-compare_table
  url: https://artifacts.apis.io/bankconvert-uk/skills/bankconvert-uk-compare_table.md
- name: enquiry-describe
  slug: bankconvert-uk-enquiry_describe
  url: https://artifacts.apis.io/bankconvert-uk/skills/bankconvert-uk-enquiry_describe.md
- name: enquiry-fields
  slug: bankconvert-uk-enquiry_fields
  url: https://artifacts.apis.io/bankconvert-uk/skills/bankconvert-uk-enquiry_fields.md
- name: submit-enquiry
  slug: bankconvert-uk-submit_enquiry
  url: https://artifacts.apis.io/bankconvert-uk/skills/bankconvert-uk-submit_enquiry.md
slug: bankconvert-uk
tags:
- Finance
- Banking
- Data Conversion
- United Kingdom
- Open Banking
website: https://bankconvert.uk/
---
