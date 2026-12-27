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
  href: https://artifacts.apis.io/keatext/plans/keatext-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keatext-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://keatext.ai
- group: start
  title: ''
  type: Portal
  url: https://keatext.ai/en/our-platform/
- group: operate
  title: ''
  type: Support
  url: https://help.keatext.ai/en/
- group: company
  title: ''
  type: Blog
  url: https://keatext.ai/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://keatext.ai/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://keatext.ai/en/request-a-demo/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keatext.ai/en/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keatext.ai/en/terms-and-conditions/
- group: build
  title: ''
  type: Integrations
  url: https://keatext.ai/en/integrations/
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/keatext
- group: auth
  title: ''
  type: Compliance
  url: https://keatext.ai/en/security/
- group: auth
  href: https://artifacts.apis.io/keatext/security/keatext-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/keatext-trust-center.yml
- group: design
  href: https://artifacts.apis.io/keatext/conformance/keatext-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keatext-conformance.yml
- group: auth
  href: https://artifacts.apis.io/keatext/security/keatext-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keatext-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/keatext/terms/keatext-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/keatext-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/keatext/privacy/keatext-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/keatext-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/keatext/compliance/keatext-compliance.yml
  title: ''
  type: Attestations
  url: compliance/keatext-compliance.yml
- group: other
  href: https://artifacts.apis.io/keatext/eligibility/keatext-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/keatext-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/keatext/ai-preferences/keatext-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/keatext-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/keatext/data-license/keatext-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/keatext-data-license.yml
created: '2026-07-17'
description: Keatext is a Montreal-based AI text analytics platform that unifies customer feedback from surveys, online reviews, and support tickets into a single dashboard and produces AI-generated reports identifying themes, sentiment, satisfaction drivers, and blind spots. It is purpose-built for customer experience (CX) teams, surfacing prioritized, actionable recommendations to improve CSAT and reduce churn. Keatext integrates natively with feedback and service platforms including SurveyMonkey, Zendesk, QuestionPro, Alchemer, ServiceNow, Qualtrics, Intercom, Salesforce, and Yotpo, and connects to 400+ additional systems through the Tray.io integration platform. Customers include Intuit, Lenovo, Hilton, and COOLA. The company does not publish a public developer REST API or OpenAPI; custom integration is handled via Tray.io and direct partner engagement. Added to the API Evangelist network as a 500 Global portfolio company.
image: https://keatext.ai/wp-content/uploads/2026/05/AI-powered-customer-feedback-insights.png
layout: provider
modified: '2026-07-19'
name: Keatext
nav: Providers
network: true
overview: 'Keatext is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Text Analytics, Customer Experience, Customer Feedback, and Sentiment Analysis.


  Keatext''s developer surface includes developer portal, support, engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: Keatext Plans Pricing
  plan_count: 5
  slug: keatext-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 15.1
      score: 9.7
      weight: 0.15
    base: 23.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.61
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 22.6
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
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keatext/keatext-2026-07-25T223541.png
security:
- kind: domain-security
  name: Keatext Domain Security
  slug: keatext-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Keatext Trust Center
  slug: keatext-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, GDPR, HIPAA-aligned
slug: keatext
tags:
- Company
- Text Analytics
- Customer Experience
- Customer Feedback
- Sentiment Analysis
- Artificial Intelligence
- Natural Language Processing
- Voice of Customer
- Software-as-a-Service
website: https://keatext.ai
---
