---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/ujet/plans/ujet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ujet-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://ujet.cx/
- group: company
  title: ''
  type: Blog
  url: https://ujet.cx/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://ujet.cx/pricing
- group: operate
  title: ''
  type: Support
  url: https://support.ujet.co
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ujet
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ujet.cx/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ujet.cx/privacy-notice
- group: operate
  title: ''
  type: StatusPage
  url: https://env.status.ujet.cx
- group: auth
  title: ''
  type: Compliance
  url: https://ujet.cx/security
- group: agent
  href: https://artifacts.apis.io/ujet/llms/ujet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ujet-llms.txt
- group: build
  href: https://artifacts.apis.io/ujet/packages/ujet-packages.yml
  title: ''
  type: Packages
  url: packages/ujet-packages.yml
- group: build
  href: https://artifacts.apis.io/ujet/packages/ujet-packages.yml
  title: ''
  type: SDKs
  url: packages/ujet-packages.yml
- group: agent
  href: https://artifacts.apis.io/ujet/well-known/ujet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ujet-well-known.yml
- group: design
  href: https://artifacts.apis.io/ujet/conformance/ujet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ujet-conformance.yml
- group: design
  href: https://artifacts.apis.io/ujet/lifecycle/ujet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ujet-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ujet/components/ujet-components.yml
  title: ''
  type: Components
  url: components/ujet-components.yml
- group: auth
  href: https://artifacts.apis.io/ujet/security/ujet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ujet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/ujet/terms/ujet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ujet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ujet/privacy/ujet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ujet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ujet/compliance/ujet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ujet-compliance.yml
- group: other
  href: https://artifacts.apis.io/ujet/eligibility/ujet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ujet-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/ujet/data-license/ujet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ujet-data-license.yml
created: '2026-07-17'
description: UJET is an AI-powered cloud contact center (CCaaS) platform that unifies voice, chat, SMS, email, WhatsApp, and in-app mobile support into a single agentic customer-experience system. Built CRM-native so PII stays in the customer's CRM rather than the contact center layer, UJET pairs its CCaaS foundation with Agentic Experience Orchestration (AXO) and Spiral conversational intelligence, and ships embedded mobile and web SDKs for in-app support. UJET is the platform behind Google Cloud's Contact Center AI (CCAI) Platform and is backed by GV, DCM Ventures, and Sapphire Ventures. Its developer documentation is login-gated; the publicly verifiable developer surface is its SDKs, GitHub organization, status page, and SLA.
image: https://assets.ujet.cx/website-mage2_Social-LI-TW.png
layout: provider
modified: '2026-07-21'
name: UJET
nav: Providers
network: true
overview: 'UJET is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Contact Center, CCaaS, and Customer Experience.


  UJET''s developer surface includes engineering blog, pricing, support, and 20 more developer resources.'
plans:
- name: UJET Plans Pricing
  plan_count: 11
  slug: ujet-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 26.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.48
  coverage:
    artifact_dirs: 18
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 27.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ujet/ujet-2026-09-02T164749.png
security:
- kind: domain-security
  name: UJET Domain Security
  slug: ujet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ujet
tags:
- Company
- Enterprise
- Contact Center
- CCaaS
- Customer Experience
- Artificial Intelligence
- Voice
- Messaging
- Support
website: https://ujet.cx/
---
