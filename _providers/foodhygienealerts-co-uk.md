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
  name: Food Hygiene Alerts Agentic Access
  operation_count: 8
  slug: foodhygienealerts-co-uk-agentic-access
  summary_line: 8 operations · 7 acting
api_count: 1
apis:
- baseURL: https://foodhygienealerts.co.uk
  baseurl_source: declared
  description: enquiry
  name: Food Hygiene Alerts Enquiry API
  slug: foodhygienealerts-co-uk-enquiry-api
- baseURL: https://foodhygienealerts.co.uk
  baseurl_source: declared
  description: checker
  name: Food Hygiene Alerts Guide API
  slug: foodhygienealerts-co-uk-guide-api
- baseURL: https://foodhygienealerts.co.uk
  baseurl_source: declared
  description: The mcp API from Food Hygiene Alerts — 1 operation(s) for mcp.
  name: Food Hygiene Alerts MCP API
  slug: foodhygienealerts-co-uk-mcp-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/agentic-access/foodhygienealerts-co-uk-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/foodhygienealerts-co-uk-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/rules/foodhygienealerts-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/foodhygienealerts-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/vocabulary/foodhygienealerts-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/foodhygienealerts-co-uk-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://foodhygienealerts.co.uk/terms
- group: design
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/errors/foodhygienealerts-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/foodhygienealerts-co-uk-problem-types.yml
- group: design
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/conformance/foodhygienealerts-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/foodhygienealerts-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/llms/foodhygienealerts-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foodhygienealerts-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/well-known/foodhygienealerts-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/foodhygienealerts-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/well-known/foodhygienealerts-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foodhygienealerts-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/hosts/foodhygienealerts-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foodhygienealerts-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/vendors/foodhygienealerts-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foodhygienealerts-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://foodhygienealerts.co.uk/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://foodhygienealerts.co.uk/privacy/
- group: auth
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/authentication/foodhygienealerts-co-uk-authentication.yml
  title: ''
  type: Authentication
  url: authentication/foodhygienealerts-co-uk-authentication.yml
- group: auth
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/security/foodhygienealerts-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/foodhygienealerts-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/foodhygienealerts-co-uk/security/foodhygienealerts-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foodhygienealerts-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foodhygienealerts.co.uk/
created: '2026-11-08'
description: Food Hygiene Alerts provides information on the UK's four food hygiene rating schemes across England, Wales, Northern Ireland and Scotland. It offers a public portal where businesses can view their hygiene ratings, understand display duties, appeal processes, re‑ratings and rights to reply. The service aggregates data from the Food Standards Agency and local authorities, presenting it in an accessible web interface for consumers and businesses alike.
image: https://foodhygienealerts.co.uk/og.png
layout: provider
modified: '2026-11-09'
name: Food Hygiene Alerts
nav: Providers
network: true
overview: 'Food Hygiene Alerts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Enquiry API, Guide API, and MCP API. Tagged areas include Food Hygiene, United Kingdom, Public Data, Health, and Compliance.


  The Food Hygiene Alerts catalog on APIs.io includes 1 Spectral governance ruleset.


  Food Hygiene Alerts'' developer surface includes authentication and 17 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Food Hygiene Alerts API Rules
  rule_count: 49
  severity_counts:
    error: 43
    hint: 0
    info: 5
    warn: 1
  slug: foodhygienealerts-co-uk-rules
screenshot: https://apis.io/screenshots/foodhygienealerts-co-uk/foodhygienealerts-co-uk-2026-12-08T210349.png
security:
- kind: authentication
  name: Food Hygiene Alerts Authentication
  slug: foodhygienealerts-co-uk-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Food Hygiene Alerts Domain Security
  slug: foodhygienealerts-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Food Hygiene Alerts Vulnerability Disclosure
  slug: foodhygienealerts-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: foodhygienealerts-co-uk-enquiry
  slug: foodhygienealerts-co-uk-enquiry
  url: https://artifacts.apis.io/foodhygienealerts-co-uk/skills/foodhygienealerts-co-uk-enquiry.md
- name: foodhygienealerts-co-uk-guide-decision-tree
  slug: foodhygienealerts-co-uk-guide-decision-tree
  url: https://artifacts.apis.io/foodhygienealerts-co-uk/skills/foodhygienealerts-co-uk-guide-decision-tree.md
- name: foodhygienealerts-co-uk-mcp-interaction
  slug: foodhygienealerts-co-uk-mcp-interaction
  url: https://artifacts.apis.io/foodhygienealerts-co-uk/skills/foodhygienealerts-co-uk-mcp-interaction.md
slug: foodhygienealerts-co-uk
tags:
- Food Hygiene
- United Kingdom
- Public Data
- Health
- Compliance
website: https://foodhygienealerts.co.uk/
---
