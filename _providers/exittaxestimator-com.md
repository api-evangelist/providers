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
  name: Exit Tax Estimator Agentic Access
  operation_count: 8
  slug: exittaxestimator-com-agentic-access
  summary_line: 8 operations · 7 acting
api_count: 1
apis:
- description: Exit Tax Estimator API provides tools to check Illinois exit tax applicability and submit enquiries.
  name: Exit Tax Estimator API
  slug: exit-tax-estimator-api
- baseURL: https://exittaxestimator.com
  baseurl_source: declared
  description: enquiry
  name: Exit Tax Estimator Enquiry API
  slug: exittaxestimator-com-enquiry-api
- baseURL: https://exittaxestimator.com
  baseurl_source: declared
  description: checker
  name: Exit Tax Estimator Guide API
  slug: exittaxestimator-com-guide-api
- baseURL: https://exittaxestimator.com
  baseurl_source: declared
  description: The mcp API from Exit Tax Estimator — 1 operation(s) for mcp.
  name: Exit Tax Estimator MCP API
  slug: exittaxestimator-com-mcp-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/exittaxestimator-com/agentic-access/exittaxestimator-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exittaxestimator-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/exittaxestimator-com/rules/exittaxestimator-com-rules.yml
  title: ''
  type: Spectral
  url: rules/exittaxestimator-com-rules.yml
- group: design
  href: https://artifacts.apis.io/exittaxestimator-com/vocabulary/exittaxestimator-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exittaxestimator-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exittaxestimator-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://exittaxestimator.com/terms
- group: design
  href: https://artifacts.apis.io/exittaxestimator-com/errors/exittaxestimator-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exittaxestimator-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exittaxestimator-com/conformance/exittaxestimator-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exittaxestimator-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exittaxestimator-com/llms/exittaxestimator-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exittaxestimator-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/exittaxestimator-com/well-known/exittaxestimator-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exittaxestimator-com-security.txt
- group: agent
  href: https://artifacts.apis.io/exittaxestimator-com/well-known/exittaxestimator-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exittaxestimator-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/exittaxestimator-com/hosts/exittaxestimator-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exittaxestimator-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/exittaxestimator-com/vendors/exittaxestimator-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exittaxestimator-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exittaxestimator.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exittaxestimator.com/privacy/
- group: auth
  href: https://artifacts.apis.io/exittaxestimator-com/authentication/exittaxestimator-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exittaxestimator-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/exittaxestimator-com/security/exittaxestimator-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exittaxestimator-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exittaxestimator-com/security/exittaxestimator-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exittaxestimator-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exittaxestimator.com/
- group: docs
  title: ''
  type: Documentation
  url: https://exittaxestimator.com/about/
- group: docs
  title: ''
  type: APIReference
  url: https://exittaxestimator.com/datasets/
- group: start
  title: ''
  type: GettingStarted
  url: https://exittaxestimator.com/part-year-state-return/
- group: operate
  title: ''
  type: Support
  url: https://exittaxestimator.com/contact/
created: '2026-11-07'
description: Exit Tax Estimator provides a free web tool that explains Illinois exit tax rules, clarifies that there is no Illinois exit tax, and outlines related state tax considerations such as New Jersey’s exit tax. The site offers detailed FAQs, guidance on filing part‑year Illinois returns, and information on residency, domicile, and multi‑state tax implications for individuals moving out of Illinois.
image: https://exittaxestimator.com/og.png
layout: provider
modified: '2026-11-09'
name: Exit Tax Estimator
nav: Providers
network: true
overview: 'Exit Tax Estimator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Enquiry API, Guide API, MCP API, and 1 more. Tagged areas include Company, Tax, Illinois, Exit Tax, and Finance.


  The Exit Tax Estimator catalog on APIs.io includes 1 Spectral governance ruleset.


  Exit Tax Estimator''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Exit Tax Estimator API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: exittaxestimator-com-rules
security:
- kind: authentication
  name: Exit Tax Estimator Authentication
  slug: exittaxestimator-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Exit Tax Estimator Domain Security
  slug: exittaxestimator-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Exit Tax Estimator Vulnerability Disclosure
  slug: exittaxestimator-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: exittaxestimator-com-mcp-guide
  slug: exittaxestimator-com-mcp-guide
  url: https://artifacts.apis.io/exittaxestimator-com/skills/exittaxestimator-com-mcp-guide.md
slug: exittaxestimator-com
tags:
- Company
- Tax
- Illinois
- Exit Tax
- Finance
website: https://exittaxestimator.com/
---
