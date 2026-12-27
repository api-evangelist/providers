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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/entytle/plans/entytle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entytle-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.entytle.com
- group: company
  title: ''
  type: Blog
  url: https://entytle.com/blogs/
- group: commercial
  title: ''
  type: Pricing
  url: https://entytle.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://entytle.com/free-trial-entytle/
- group: start
  title: ''
  type: Login
  url: https://insyghts.entytle.com/en/login
- group: operate
  title: ''
  type: Support
  url: https://entytle.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entytle.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entytle.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://entytle.com/compliance/
- group: auth
  href: https://artifacts.apis.io/entytle/security/entytle-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/entytle-trust-center.yml
- group: design
  href: https://artifacts.apis.io/entytle/conformance/entytle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entytle-conformance.yml
- group: auth
  href: https://artifacts.apis.io/entytle/security/entytle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entytle-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/entytle/llms/entytle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entytle-llms.txt
- group: commercial
  href: https://artifacts.apis.io/entytle/terms/entytle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/entytle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/entytle/privacy/entytle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/entytle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/entytle/compliance/entytle-compliance.yml
  title: ''
  type: Attestations
  url: compliance/entytle-compliance.yml
- group: other
  href: https://artifacts.apis.io/entytle/eligibility/entytle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/entytle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/entytle/ai-preferences/entytle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/entytle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/entytle/data-license/entytle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/entytle-data-license.yml
created: '2026-07-17'
description: Entytle, Inc. (founded 2014, Austin, Texas) provides an Installed Base Intelligence SaaS platform for equipment manufacturers (OEMs). It unifies fragmented data from ERP, CRM, FSM systems, and spreadsheets into a single "Source of Truth" for an OEM's installed base, then applies purpose-built AI and a Data Quality Engine to surface aftermarket revenue opportunities, predict parts/service/upgrade needs, and prevent customer churn. Products include Aftermarket IQ (IB 360, Customer Central, Customer Loyalty Manager, Predictive Opportunities, Wallet Share Assessment), an AI Quote Agent, Asset Lifecycle Management, IB HealthCheck, and a Data Quality Engine. Customers include Johnson Controls, Baker Hughes, Xylem, GEA, Dematic, Duravant, and Peerless Pump. Surfaced as an Accel portfolio company and enriched from Entytle's public surface; Entytle exposes an enterprise application (Entytle Insyghts) but publishes no public developer API, OpenAPI, or SDK.
image: https://entytle.com/wp-content/uploads/2024/07/entytle-logo-resized.png
layout: provider
modified: '2026-07-19'
name: Entytle
nav: Providers
network: true
overview: 'Entytle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Installed Base Intelligence, Aftermarket, and Manufacturing.


  Entytle''s developer surface includes engineering blog, pricing, signup flow, support, and 16 more developer resources.'
plans:
- name: Entytle Plans Pricing
  plan_count: 2
  slug: entytle-plans-pricing
random_paper: 13
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.23
      facet: regulatory
      mean: 15.1
      score: 16.6
      weight: 0.15
    base: 24.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.67
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 24.7
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/entytle/entytle-2026-07-25T213438.png
security:
- kind: domain-security
  name: Entytle Domain Security
  slug: entytle-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Entytle Trust Center
  slug: entytle-trust-center
  summary_line: SOC 2, GDPR
slug: entytle
tags:
- Company
- Enterprise
- Installed Base Intelligence
- Aftermarket
- Manufacturing
- OEM
- Industrial
- Software-as-a-Service
- Artificial Intelligence
- Data Quality
website: https://www.entytle.com
---
