---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Zynk provides a low-code data integration platform connecting accounting, ERP, ecommerce, CRM and marketplace systems.
  name: Zynk API
  slug: zynk-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/zynk/plans/zynk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zynk-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.zynk.com/
- group: agent
  href: https://artifacts.apis.io/zynk/llms/zynk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zynk-llms.txt
- group: other
  href: https://artifacts.apis.io/zynk/hosts/zynk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zynk-hosts.yml
- group: other
  href: https://artifacts.apis.io/zynk/vendors/zynk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zynk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zynk.com/legal/terms-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.zynk.com
- group: auth
  title: ''
  type: Security
  url: https://zynk.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zynk.com/legal/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://zynk.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://zynk.com/articles/category/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zynksoftware
- group: auth
  href: https://artifacts.apis.io/zynk/security/zynk-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zynk-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zynk/security/zynk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zynk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zynk.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zynk.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.zynk.com
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zynk.com/workflow/
- group: operate
  title: ''
  type: Support
  url: https://zynk.com/contact
- group: other
  href: https://artifacts.apis.io/zynk/compliance/zynk-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zynk-compliance.yml
created: '2026-10-21'
description: Zynk Software Limited provides a platform for integrating and managing software services, offering APIs that enable developers to automate workflows, access data, and embed functionality into their applications. The company focuses on delivering robust, secure, and scalable solutions for enterprise and SaaS environments, with comprehensive documentation and support resources to facilitate rapid development and integration.
image: https://zynk.com/og-default.png
layout: provider
modified: '2026-10-21'
name: Zynk Software Limited
nav: Providers
network: true
overview: 'Zynk Software Limited is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Integration, Automation, Software-as-a-Service, and Enterprise.


  Zynk Software Limited''s developer surface includes pricing, documentation, getting-started guide, support, and 16 more developer resources.'
plans:
- name: Zynk Software Limited Plans Pricing
  plan_count: 4
  slug: zynk-plans-pricing
random_paper: 20
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 30.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.8
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 31.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zynk/zynk-2026-11-03T150558.png
security:
- kind: domain-security
  name: Zynk Software Limited Domain Security
  slug: zynk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zynk Software Limited Trust Center
  slug: zynk-trust-center
  summary_line: ISO 27001, GDPR
slug: zynk
tags:
- Company
- Integration
- Automation
- Software-as-a-Service
- Enterprise
website: https://zynk.com/
---
