---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://sourceday.com/feed/
- group: company
  title: ''
  type: Website
  url: https://sourceday.com
- group: operate
  title: ''
  type: Support
  url: https://support.sourceday.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://sourceday.com/blog/
- group: start
  title: ''
  type: SignUp
  url: https://sourceday.com/demo/
- group: start
  title: ''
  type: Login
  url: https://login.sourceday.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sourceday.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sourceday.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/sourceday/security/sourceday-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sourceday-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/sourceday/terms/sourceday-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sourceday-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sourceday/privacy/sourceday-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sourceday-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sourceday/eligibility/sourceday-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sourceday-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sourceday/ai-preferences/sourceday-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sourceday-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/sourceday/data-license/sourceday-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sourceday-data-license.yml
created: '2026-07-17'
description: SourceDay is an AI-driven supplier collaboration and purchase order (PO) management platform for manufacturers and distributors. It synchronizes buyers, suppliers, and ERP systems in real time to prevent supply chain disruptions, automating PO change management, shipment visibility, supplier scorecards, and request-for-quote (RFQ) workflows. SourceDay reports managing more than $5B in quarterly direct spend across 100K+ activated suppliers, with 500+ certified ERP integrations spanning Acumatica, Epicor (Kinetic and Prophet 21), Infor, and NetSuite. Integration is delivered through certified ERP connectors rather than a public self-serve developer API; there is no public API documentation, developer portal, or published OpenAPI at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sourceday.png
layout: provider
modified: '2026-10-06'
name: Sourceday
nav: Providers
network: true
overview: 'Sourceday is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supply Chain, Purchase Orders, Supplier Management, and Procurement.


  Sourceday''s developer surface includes support, engineering blog, signup flow, and 11 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.75
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sourceday/sourceday-2026-09-02T160249.png
security:
- kind: domain-security
  name: Sourceday Domain Security
  slug: sourceday-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sourceday
tags:
- Company
- Supply Chain
- Purchase Orders
- Supplier Management
- Procurement
- ERP Integration
- Manufacturing
- Software-as-a-Service
website: https://sourceday.com
---
