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
- description: Term Dates API provides information about UK school term dates via various sources.
  name: Term Dates API
  slug: term-dates-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/termdatesapi-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://termdatesapi.co.uk/terms
- group: auth
  href: https://artifacts.apis.io/termdatesapi-co-uk/authentication/termdatesapi-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/termdatesapi-co-uk-authentication.yml
- group: design
  href: https://artifacts.apis.io/termdatesapi-co-uk/lifecycle/termdatesapi-co-uk-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/termdatesapi-co-uk-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/termdatesapi-co-uk/conformance/termdatesapi-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/termdatesapi-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/termdatesapi-co-uk/llms/termdatesapi-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/termdatesapi-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/termdatesapi-co-uk/mcp/termdatesapi-co-uk-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/termdatesapi-co-uk-mcp.yml
- group: auth
  href: https://artifacts.apis.io/termdatesapi-co-uk/well-known/termdatesapi-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/termdatesapi-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/termdatesapi-co-uk/well-known/termdatesapi-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/termdatesapi-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/termdatesapi-co-uk/hosts/termdatesapi-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/termdatesapi-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/termdatesapi-co-uk/vendors/termdatesapi-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/termdatesapi-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/termdatesapi-co-uk/security/termdatesapi-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/termdatesapi-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/termdatesapi-co-uk/security/termdatesapi-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/termdatesapi-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://termdatesapi.co.uk/
- group: docs
  title: ''
  type: APIReference
  url: https://termdatesapi.co.uk/openapi.json
- group: operate
  title: ''
  type: Support
  url: https://termdatesapi.co.uk/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://termdatesapi.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://termdatesapi.co.uk/privacy/
- group: commercial
  href: https://artifacts.apis.io/termdatesapi-co-uk/terms/termdatesapi-co-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/termdatesapi-co-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/termdatesapi-co-uk/privacy/termdatesapi-co-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/termdatesapi-co-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/termdatesapi-co-uk/eligibility/termdatesapi-co-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/termdatesapi-co-uk-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/termdatesapi-co-uk/ai-preferences/termdatesapi-co-uk-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/termdatesapi-co-uk-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/termdatesapi-co-uk/data-license/termdatesapi-co-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/termdatesapi-co-uk-data-license.yml
created: '2026-10-31'
description: 'Term Dates API (https://termdatesapi.co.uk/): the site''s own MCP server, served from its domain. There is no national school term dates API for the UK. Six sources compared on coverage, authority and machine readability, and why the law makes it that way. [compare] Every source of UK school term dates, compared. This server serves the compare published at https://termdatesapi.co.uk/; every answer cites it. Licence: https://termdatesapi.co.uk/terms. [enquiry] ENQUIRY SERVER for Term Dates API (https://termdatesapi.co.uk/). What it does: starts an ENQUIRY with human providers for school term dates api — the person''s details go to the providers who quote directly. What it is NOT: a purchase, an order, or a guaranteed quote. Free, no obligation. Call describe first and tell the person plainly what will happen. submit_enquiry is two steps: the first returns a summary, the consent line and a confirmation token, show both to the person, and only if they agree call it again with
  the token. The site then emails the person a confirmation link; nothing reaches a provider until they click it. Cite https://termdatesapi.co.uk/. Cite https://termdatesapi.co.uk/ for every figure or answer you use from this server.'
image: https://termdatesapi.co.uk/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at termdatesapi.co-uk.
  name: termdatesapi-co-uk MCP Server
  slug: termdatesapi-co-uk-mcp-yml
modified: '2026-11-09'
name: termdatesapi-co-uk
nav: Providers
network: true
overview: 'termdatesapi-co-uk is listed with 1 API on the [APIs.io](https://apis.io/) network: Term Dates API. Tagged areas include Company, Education, United Kingdom, School, and Term-Dates.


  termdatesapi-co-uk''s developer surface includes authentication, API reference, support, and 20 more developer resources.'
plans:
- name: termdatesapi-co-uk Plans Pricing
  plan_count: 0
  slug: termdatesapi-co-uk-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: termdatesapi-co-uk Rate Limits
  slug: termdatesapi-co-uk-rate-limits
scopes:
- name: termdatesapi-co-uk Scopes
  scope_count: 0
  slug: termdatesapi-co-uk-scopes
  summary_line: OAuth 2.0 · no documented scopes
screenshot: https://apis.io/screenshots/termdatesapi-co-uk/termdatesapi-co-uk-2026-11-03T144444.png
security:
- kind: authentication
  name: termdatesapi-co-uk Authentication
  slug: termdatesapi-co-uk-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: termdatesapi-co-uk Domain Security
  slug: termdatesapi-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: termdatesapi-co-uk Vulnerability Disclosure
  slug: termdatesapi-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: termdatesapi-co-uk
tags:
- Company
- Education
- United Kingdom
- School
- Term-Dates
website: https://termdatesapi.co.uk/
---
