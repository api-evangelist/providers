---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
api_count: 1
apis:
- description: Borehole Drilling Cost API provides enquiry tools for obtaining drilling cost quotes via a JSON-RPC MCP server.
  name: Borehole Drilling Cost API
  slug: borehole-drilling-cost-api
- baseURL: https://boreholedrillingcost.co.uk
  baseurl_source: declared
  conformant_ops: 0
  description: 'Borehole Drilling Cost (https://boreholedrillingcost.co.uk/): the site''s own MCP server, served from its domain. Borehole drilling costs £50–£100 per metre drilled; a full private water supply install'
  name: Borehole Drilling Cost API API
  slug: borehole-drilling-cost-api-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/rules/boreholedrillingcost-co-uk-rules.yml
  title: ''
  type: Spectral
  url: rules/boreholedrillingcost-co-uk-rules.yml
- group: design
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/vocabulary/boreholedrillingcost-co-uk-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/boreholedrillingcost-co-uk-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/conformance/boreholedrillingcost-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/boreholedrillingcost-co-uk-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://boreholedrillingcost.co.uk/terms
- group: design
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/errors/boreholedrillingcost-co-uk-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/boreholedrillingcost-co-uk-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/llms/boreholedrillingcost-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/boreholedrillingcost-co-uk-llms.txt
- group: auth
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/well-known/boreholedrillingcost-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/boreholedrillingcost-co-uk-security.txt
- group: agent
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/well-known/boreholedrillingcost-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boreholedrillingcost-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/hosts/boreholedrillingcost-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boreholedrillingcost-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/vendors/boreholedrillingcost-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boreholedrillingcost-co-uk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/security/boreholedrillingcost-co-uk-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/boreholedrillingcost-co-uk-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/security/boreholedrillingcost-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boreholedrillingcost-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boreholedrillingcost.co.uk/
- group: operate
  title: ''
  type: Contact
  url: https://boreholedrillingcost.co.uk/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boreholedrillingcost.co.uk/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boreholedrillingcost.co.uk/terms/
- group: commercial
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/terms/boreholedrillingcost-co-uk-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boreholedrillingcost-co-uk-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/privacy/boreholedrillingcost-co-uk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boreholedrillingcost-co-uk-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/eligibility/boreholedrillingcost-co-uk-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/boreholedrillingcost-co-uk-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/boreholedrillingcost-co-uk/data-license/boreholedrillingcost-co-uk-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boreholedrillingcost-co-uk-data-license.yml
created: '2026-11-03'
description: Borehole Drilling Cost UK provides detailed information, pricing guides, and expert advice on drilling water boreholes across the United Kingdom. The site offers cost per metre data, licensing requirements, heat‑pump borehole costs, water testing guidance, and a marketplace for obtaining quotes from local drilling contractors. Updated regularly with market data and regulatory links, it serves homeowners, farmers, and commercial developers seeking reliable borehole cost estimates and related services.
image: https://boreholedrillingcost.co.uk/og.png
layout: provider
modified: '2026-11-09'
name: Borehole Drilling Cost UK
nav: Providers
network: true
overview: 'Borehole Drilling Cost UK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Borehole Drilling Cost API API, and 1 more. Tagged areas include Water, Drilling, Cost, United Kingdom, and Borehole.


  The Borehole Drilling Cost UK catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Borehole Drilling Cost UK API Rules
  rule_count: 48
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 1
  slug: boreholedrillingcost-co-uk-rules
security:
- kind: domain-security
  name: Borehole Drilling Cost UK Domain Security
  slug: boreholedrillingcost-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Borehole Drilling Cost UK Vulnerability Disclosure
  slug: boreholedrillingcost-co-uk-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: boreholedrillingcost-co-uk
tags:
- Water
- Drilling
- Cost
- United Kingdom
- Borehole
website: https://boreholedrillingcost.co.uk/
---
