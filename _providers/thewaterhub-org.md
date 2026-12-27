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
- description: 'The Water Hub: the median advertised water softener system price, read from verified brand product pages (August 2026), served as an agent-callable dataset with its source and licence on every answer.'
  name: The Water Hub API
  slug: thewaterhub-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/thewaterhub-org/vocabulary/thewaterhub-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thewaterhub-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/thewaterhub-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://thewaterhub.org/terms
- group: auth
  href: https://artifacts.apis.io/thewaterhub-org/authentication/thewaterhub-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thewaterhub-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/thewaterhub-org/conformance/thewaterhub-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thewaterhub-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thewaterhub-org/llms/thewaterhub-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thewaterhub-org-llms.txt
- group: build
  href: https://artifacts.apis.io/thewaterhub-org/mcp/thewaterhub-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/thewaterhub-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/thewaterhub-org/mcp/thewaterhub-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thewaterhub-org-mcp.yml
- group: auth
  href: https://artifacts.apis.io/thewaterhub-org/well-known/thewaterhub-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/thewaterhub-org-security.txt
- group: agent
  href: https://artifacts.apis.io/thewaterhub-org/well-known/thewaterhub-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thewaterhub-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/thewaterhub-org/hosts/thewaterhub-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thewaterhub-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/thewaterhub-org/vendors/thewaterhub-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thewaterhub-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/thewaterhub-org/security/thewaterhub-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/thewaterhub-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/thewaterhub-org/security/thewaterhub-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thewaterhub-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thewaterhub.org/
- group: docs
  title: ''
  type: APIReference
  url: https://thewaterhub.org/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thewaterhub.org/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thewaterhub.org/privacy/
- group: commercial
  href: https://artifacts.apis.io/thewaterhub-org/terms/thewaterhub-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/thewaterhub-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/thewaterhub-org/privacy/thewaterhub-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/thewaterhub-org-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/thewaterhub-org/data-license/thewaterhub-org-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/thewaterhub-org-data-license.yml
created: '2026-10-30'
description: The Water Hub provides a dataset of median advertised residential water softener system prices, sourced from verified brand product pages as of August 2026. The site offers an MCP server exposing tools to query dataset columns, search, retrieve rows, compare, and compute statistics. All figures are cited with source URLs and licensed under the site's terms.
image: https://thewaterhub.org/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at thewaterhub.org.
  name: thewaterhub-org MCP Server
  slug: thewaterhub-org-mcp-yml
modified: '2026-11-09'
name: thewaterhub-org
nav: Providers
network: true
overview: 'thewaterhub-org publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: The Water Hub API. Tagged areas include Company, Water, Pricing, and Datasets.


  thewaterhub-org''s developer surface includes authentication, API reference, and 19 more developer resources.'
plans:
- name: thewaterhub-org Plans Pricing
  plan_count: 0
  slug: thewaterhub-org-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: thewaterhub-org Rate Limits
  slug: thewaterhub-org-rate-limits
screenshot: https://apis.io/screenshots/thewaterhub-org/thewaterhub-org-2026-11-03T144646.png
security:
- kind: authentication
  name: thewaterhub-org Authentication
  slug: thewaterhub-org-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: thewaterhub-org Domain Security
  slug: thewaterhub-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: thewaterhub-org Vulnerability Disclosure
  slug: thewaterhub-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: dataset
  slug: thewaterhub-org-dataset
  url: https://artifacts.apis.io/thewaterhub-org/skills/thewaterhub-org-dataset.md
- name: enquiry
  slug: thewaterhub-org-enquiry
  url: https://artifacts.apis.io/thewaterhub-org/skills/thewaterhub-org-enquiry.md
slug: thewaterhub-org
tags:
- Company
- Water
- Pricing
- Datasets
website: https://thewaterhub.org/
---
