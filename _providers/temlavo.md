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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.temlavo.com
  baseurl_source: declared
  description: Invoice document operations of the Temlavo Invoice Extraction API (OpenAPI 3.1, version 1.0.0) — create an invoice document and receive an upload authorization, confirm a direct upload so it is admitt
  name: Temlavo Documents API
  slug: temlavo-documents-api
- baseURL: https://api.temlavo.com
  baseurl_source: declared
  description: Usage operation of the Temlavo Invoice Extraction API — retrieve current or historical processing usage for the account. Bearer API key authentication.
  name: Temlavo Usage API
  slug: temlavo-usage-api
artifact_total: 8
common:
- group: other
  href: https://artifacts.apis.io/temlavo/capabilities/temlavo-capability-edges.yml
  title: Temlavo Business Capability Map
  type: CapabilityMap
  url: capabilities/temlavo-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/temlavo/plans/temlavo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/temlavo-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/temlavo/security/temlavo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/temlavo-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/temlavo/llms/temlavo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/temlavo-llms.txt
- group: other
  href: https://artifacts.apis.io/temlavo/hosts/temlavo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/temlavo-hosts.yml
- group: other
  href: https://artifacts.apis.io/temlavo/vendors/temlavo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/temlavo-vendors.yml
- group: build
  href: https://artifacts.apis.io/temlavo/packages/temlavo-packages.yml
  title: ''
  type: Packages
  url: packages/temlavo-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://temlavo.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://www.npmjs.com/package/@temlavo/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://temlavo.com/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://temlavo.com/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/temlavo/security/temlavo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/temlavo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/temlavo/security/temlavo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temlavo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://temlavo.com
- group: docs
  title: ''
  type: Documentation
  url: https://temlavo.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://temlavo.com/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://temlavo.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://temlavo.com/security
- group: start
  title: ''
  type: SignUp
  url: https://temlavo.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://temlavo.com/sign-in
- group: commercial
  href: https://artifacts.apis.io/temlavo/terms/temlavo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/temlavo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/temlavo/privacy/temlavo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/temlavo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/temlavo/eligibility/temlavo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/temlavo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/temlavo/ai-preferences/temlavo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/temlavo-ai-preferences.yml
created: '2026-10-02'
description: Temlavo provides an Invoice Extraction API that transforms invoice PDFs and images into structured JSON accounting data. The service extracts line items, performs consistency checks, flags duplicate signals, and supplies explicit review outcomes. It aims to streamline automation workflows for developers handling financial documents.
finops:
- has_sources: true
  method: derived
  name: Temlavo Finops
  primary_unit: subscription
  service_category: ''
  slug: temlavo-finops
  template: false
image: https://temlavo.com/opengraph-image-1c1a04?1ecd09803a86c066
layout: provider
modified: '2026-10-05'
name: Temlavo
nav: Providers
network: true
overview: 'Temlavo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Documents API and Usage API. Tagged areas include Company, Invoices, Extraction, and Accounting.


  The Temlavo catalog on APIs.io includes 1 Spectral governance ruleset.


  Temlavo''s developer surface includes API reference, documentation, pricing, support, signup flow, and 19 more developer resources.'
plans:
- name: Temlavo Plans Pricing
  plan_count: 3
  slug: temlavo-plans-pricing
- name: Temlavo Price Estimates
  plan_count: 0
  slug: temlavo-price-estimates
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Temlavo API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 4
  slug: temlavo-rules
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.22
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.9
    catalog_earned_first_party: 12.0
    catalog_gap: 58.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 13.6
    contract_quality: 63.3
    developer_ergonomics: 37.2
    discoverability: 64.3
    operational_transparency: 9.5
  previous_composite: 49.2
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/temlavo/temlavo-2026-10-11T130742.png
security:
- kind: domain-security
  name: Temlavo Domain Security
  slug: temlavo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Temlavo Vulnerability Disclosure
  slug: temlavo-vulnerability-disclosure
  summary_line: no policy recorded
slug: temlavo
tags:
- Company
- Invoices
- Extraction
- Accounting
website: https://temlavo.com
---
