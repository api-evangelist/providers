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
- group: company
  title: ''
  type: Website
  url: https://archlet.io/
- group: company
  title: ''
  type: About
  url: https://archlet.io/about
- group: build
  title: ''
  type: Integrations
  url: https://archlet.io/product/integrations
- group: company
  title: ''
  type: Partners
  url: https://archlet.io/partners
- group: start
  title: ''
  type: Login
  url: https://app.archlet.io/sign-in
- group: start
  title: ''
  type: SignUp
  url: https://archlet.io/request-a-demo
- group: company
  title: ''
  type: Blog
  url: https://www.archlet.io/resources
- group: operate
  title: ''
  type: Support
  url: https://help.archlet.io/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.archlet.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://archlet.io/terms-of-use
- group: commercial
  title: ''
  type: TermsOfService
  url: https://archlet.io/archlet-saas-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://archlet.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.archlet.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.archlet.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.archlet.io/
- group: agent
  href: https://artifacts.apis.io/archlet/llms/archlet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/archlet-llms.txt
- group: design
  href: https://artifacts.apis.io/archlet/lifecycle/archlet-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/archlet-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/archlet/security/archlet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/archlet-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/archlet/terms/archlet-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/archlet-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/archlet/privacy/archlet-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/archlet-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/archlet/compliance/archlet-compliance.yml
  title: ''
  type: Attestations
  url: compliance/archlet-compliance.yml
- group: other
  href: https://artifacts.apis.io/archlet/eligibility/archlet-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/archlet-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/archlet/ai-preferences/archlet-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/archlet-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/archlet/data-license/archlet-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/archlet-data-license.yml
created: '2026-07-17'
description: Archlet is an AI-native eSourcing, sourcing-optimization and eAuction platform, founded in 2018 in Zurich, Switzerland, that helps procurement teams run RFIs, RFPs, RFQs and reverse auctions faster and with more transparency. Its Spark AI engine automates RFx setup, auction configuration, scenario generation and bid summarization, while advanced bid analytics and scenario optimization unlock savings across strategic, tactical and tail-spend sourcing. Archlet exposes open, well-documented APIs for intake, CLM, reporting, supplier management and data-lake integrations that sync bi-directionally with ERP and P2P systems such as SAP, SAP Ariba, Coupa and Oracle. Trusted by enterprises including PepsiCo, TotalEnergies, Bosch, Walmart and FedEx, and backed by HV Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/archlet.png
layout: provider
modified: '2026-07-18'
name: Archlet
nav: Providers
network: true
overview: 'Archlet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Enterprise Software, Procurement, Sourcing, and E-sourcing.


  Archlet''s developer surface includes signup flow, engineering blog, support, and 21 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 20.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 20.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.28
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 20.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/archlet/archlet-2026-07-25T201048.png
security:
- kind: domain-security
  name: Archlet Domain Security
  slug: archlet-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: trust-center
  name: Archlet Trust Center
  slug: archlet-trust-center
  summary_line: ISO 27001
slug: archlet
tags:
- Company
- Ai Enterprise Software
- Procurement
- Sourcing
- E-sourcing
- E Auctions
- Sourcing Optimization
- Supply Chain
- Spend Management
- Enterprise Software
- Artificial Intelligence
website: https://archlet.io/
---
