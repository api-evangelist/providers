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
- group: auth
  href: https://artifacts.apis.io/choco/security/choco-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/choco-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/choco/security/choco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/choco-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://choco.com/us/
- group: start
  title: ''
  type: Login
  url: https://web.choco.com
- group: operate
  title: ''
  type: Support
  url: https://help.choco.com/en/
- group: build
  title: ERP Integrations
  type: Integrations
  url: https://help.choco.com/en/
- group: company
  title: ''
  type: Blog
  url: https://choco.com/us/stories
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chocoapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/choco-app
- group: commercial
  title: ''
  type: TermsOfService
  url: https://choco.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://choco.com/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/choco/terms/choco-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/choco-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/choco/compliance/choco-compliance.yml
  title: ''
  type: Attestations
  url: compliance/choco-compliance.yml
- group: other
  href: https://artifacts.apis.io/choco/eligibility/choco-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/choco-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/choco/ai-preferences/choco-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/choco-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/choco/data-license/choco-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/choco-data-license.yml
created: '2026-06-02'
description: Choco is an AI-powered digital ordering platform that simplifies how restaurants order from their food suppliers and distributors. Serving tens of thousands of distributors and over one hundred thousand buyers across the US, UK, Europe, and the GCC, Choco lets restaurateurs place orders and chat with all their suppliers in one app while converting orders into a supplier's preferred format (email, WhatsApp, text, fax, or direct ERP integration). Choco connects to supplier ERP systems such as Entree, NetSuite, QuickBooks, Microsoft Dynamics, Target Data System, NCR, Sage, and Odoo, and uses AI — including OrderAgent for multimodal order capture and VoiceAgent built on OpenAI's Realtime API — to turn emails, texts, images, and documents into structured, ERP-ready orders. Choco does not publish a public developer API; integration is delivered through managed ERP connections, and its public GitHub organization (chocoapp) hosts only internal data-engineering and infrastructure tooling
  rather than client SDKs or API specifications.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/choco.png
layout: provider
modified: '2026-06-02'
name: Choco
nav: Providers
network: true
overview: 'Choco is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Restaurant, Ordering, Food Distribution, Suppliers, and ERP Integration.


  Choco''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 15.1
      score: 9.8
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 14.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/choco/choco-2026-06-20T174321.png
security:
- kind: domain-security
  name: Choco Domain Security
  slug: choco-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Choco Trust Center
  slug: choco-trust-center
  summary_line: SOC 2
slug: choco
tags:
- Restaurant
- Ordering
- Food Distribution
- Suppliers
- ERP Integration
- Artificial Intelligence
- Supply Chain
- Food Service
website: https://choco.com/us/
---
