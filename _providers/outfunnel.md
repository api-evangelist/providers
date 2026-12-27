---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Outfunnel provides a sales and marketing workflow platform with API documentation at the support site.
  name: Outfunnel API
  slug: outfunnel-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/outfunnel/plans/outfunnel-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/outfunnel-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/outfunnel/llms/outfunnel-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outfunnel-llms.txt
- group: auth
  href: https://artifacts.apis.io/outfunnel/well-known/outfunnel-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/outfunnel-support-security.txt
- group: agent
  href: https://artifacts.apis.io/outfunnel/well-known/outfunnel-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outfunnel-well-known.yml
- group: other
  href: https://artifacts.apis.io/outfunnel/hosts/outfunnel-hosts.yml
  title: ''
  type: Hosts
  url: hosts/outfunnel-hosts.yml
- group: other
  href: https://artifacts.apis.io/outfunnel/vendors/outfunnel-vendors.yml
  title: ''
  type: Vendors
  url: vendors/outfunnel-vendors.yml
- group: auth
  href: https://artifacts.apis.io/outfunnel/security/outfunnel-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outfunnel-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://outfunnel.com/
- group: docs
  title: ''
  type: Documentation
  url: https://outfunnel.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://outfunnel.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://outfunnel.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://support.outfunnel.com/en/
- group: company
  title: ''
  type: About
  url: https://outfunnel.com/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://outfunnel.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://outfunnel.com/terms/
- group: commercial
  href: https://artifacts.apis.io/outfunnel/terms/outfunnel-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/outfunnel-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/outfunnel/privacy/outfunnel-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/outfunnel-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/outfunnel/eligibility/outfunnel-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/outfunnel-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/outfunnel/data-license/outfunnel-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/outfunnel-data-license.yml
coverage:
  checked: '2026-10-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract was found on the provider's API host.
  evidence:
  - status: 404
    url: https://api.outfunnel.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-21'
description: Outfunnel provides a sales and marketing workflow platform that synchronizes CRM data with email, spreadsheet, and other marketing tools, automating data flow to eliminate manual work. The service offers features such as contact syncing, engagement tracking, lead forms, integrations with popular apps, pricing plans for startups to enterprises, a help center, blog, and resources. It aims to give sales teams more context and streamline marketing operations across platforms.
image: https://outfunnel.com/wp-content/uploads/2021/03/outfunnel-connecting-things-transparent-square.png
layout: provider
modified: '2026-10-21'
name: Outfunnel
nav: Providers
network: true
overview: 'Outfunnel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Marketing, Automation, and Integration.


  Outfunnel''s developer surface includes documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: Outfunnel Plans Pricing
  plan_count: 3
  slug: outfunnel-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 24.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.94
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 9.5
  previous_composite: 24.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/outfunnel/outfunnel-2026-11-03T140811.png
security:
- kind: domain-security
  name: Outfunnel Domain Security
  slug: outfunnel-domain-security
  summary_line: TLSv1.3 · DMARC
slug: outfunnel
tags:
- Company
- Sales
- Marketing
- Automation
- Integration
website: https://outfunnel.com/
---
