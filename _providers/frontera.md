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
artifact_total: 1
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://fronterahealth.com/feed/
- group: auth
  href: https://artifacts.apis.io/frontera/security/frontera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fronterahealth.com/
- group: start
  title: ''
  type: Login
  url: https://portal.fronterahealth.com/
- group: start
  title: ''
  type: SignUp
  url: https://fronterahealth.com/demo/
- group: operate
  title: ''
  type: Support
  url: https://fronterahealth.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fronterahealth.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fronterahealth.com/terms-of-use/
- group: commercial
  href: https://artifacts.apis.io/frontera/terms/frontera-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/frontera-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/frontera/privacy/frontera-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/frontera-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/frontera/eligibility/frontera-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/frontera-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/frontera/ai-preferences/frontera-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/frontera-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/frontera/data-license/frontera-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/frontera-data-license.yml
created: '2026-07-17'
description: Frontera (Frontera Health) is an AI-assisted clinical documentation company for behavioral health. Its software automates assessment and diagnosis report writing for Board Certified Behavior Analysts (BCBAs) and clinical psychologists working in Applied Behavior Analysis (ABA) and autism care, cutting report time from 6-10 hours to 2-3 hours. The platform pairs a BCBA-trained AI Assessment Builder and Diagnosis Builder with digital phenotyping, and is delivered as a HIPAA-compliant web application (customer login at portal.fronterahealth.com) rather than a public API. Frontera is a venture-backed portfolio company of Lightspeed Venture Partners. This API Evangelist profile tracks the company's public developer and security surface; as of this pass Frontera publishes no public API, developer portal, OpenAPI, SDKs, or MCP server.
image: https://fronterahealth.com/wp-content/uploads/Frontera-Health-Featured-Image.webp
layout: provider
modified: '2026-10-06'
name: Frontera
nav: Providers
network: true
overview: 'Frontera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Behavioral Health, Artificial Intelligence, and Clinical Documentation.


  Frontera''s developer surface includes signup flow, support, and 11 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 14.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.56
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
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frontera/frontera-2026-07-25T215227.png
security:
- kind: domain-security
  name: Frontera Domain Security
  slug: frontera-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: frontera
tags:
- Company
- Healthcare
- Behavioral Health
- Artificial Intelligence
- Clinical Documentation
- ABA Therapy
- Autism Care
- HIPAA
website: https://fronterahealth.com/
---
