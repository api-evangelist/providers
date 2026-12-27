---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/polimorphic/plans/polimorphic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/polimorphic-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.polimorphic.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.polimorphic.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://www.polimorphic.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.polimorphic.com/blogs
- group: start
  title: ''
  type: Login
  url: https://app.polimorphic.com
- group: start
  title: ''
  type: SignUp
  url: https://www.polimorphic.com/request-a-demo
- group: operate
  title: ''
  type: Support
  url: https://www.polimorphic.com/implementation-and-customers-success
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.polimorphic.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polimorphic.com/privacy-policy
- group: other
  title: ''
  type: Accessibility
  url: https://www.polimorphic.com/accessibility-statement
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.polimorphic.com/
- group: auth
  href: https://artifacts.apis.io/polimorphic/security/polimorphic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polimorphic-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/polimorphic/terms/polimorphic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/polimorphic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/polimorphic/privacy/polimorphic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/polimorphic-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/polimorphic/compliance/polimorphic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/polimorphic-compliance.yml
- group: other
  href: https://artifacts.apis.io/polimorphic/eligibility/polimorphic-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/polimorphic-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/polimorphic/data-license/polimorphic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/polimorphic-data-license.yml
created: '2026-07-17'
description: Polimorphic is a New York-based government technology company building a complete AI platform for local, county, state, and federal government service delivery. Its product suite pairs a Constituent Relationship Manager (CRM) with an AI Chatbot & Search, a Voice Agent (VoiceAI), and Workflows so public agencies can answer residents 24/7 in 75+ languages and guide them through permits, licenses, applications, and payments from intake to resolution. Polimorphic connects to existing government systems of record (ArcGIS, Tyler, Accela, Salesforce, Laserfiche, Stripe, and more) and is used by 200+ public-sector departments serving tens of millions of residents. Founded by Parth Shah (CEO) and Daniel Smith (CTO), the company is backed by General Catalyst, M13, and Shine.
image: https://s3-us-east-2.amazonaws.com/polimorphic-sha256/assets/favicon.ico
layout: provider
modified: '2026-07-20'
name: Polimorphic
nav: Providers
network: true
overview: 'Polimorphic is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, GovTech, Government, Artificial Intelligence, and CRM.


  Polimorphic''s developer surface includes pricing, engineering blog, signup flow, support, and 14 more developer resources.'
plans:
- name: Polimorphic Plans Pricing
  plan_count: 5
  slug: polimorphic-plans-pricing
random_paper: 30
score:
  band: emerging
  composite: 21.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.5
      facet: regulatory
      mean: 13.3
      score: 10.0
      weight: 0.15
    base: 21.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/polimorphic/polimorphic-2026-09-02T151701.png
security:
- kind: domain-security
  name: Polimorphic Domain Security
  slug: polimorphic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Polimorphic Trust Center
  slug: polimorphic-trust-center
  summary_line: trust center published
slug: polimorphic
tags:
- Company
- GovTech
- Government
- Artificial Intelligence
- CRM
- Workflows
- Public Sector
- Constituent Services
- Voice AI
- Chatbots
website: https://www.polimorphic.com/
---
