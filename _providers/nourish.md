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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: No public developer API is offered; documentation site at dev.nourish.com
  name: Nourish API
  slug: nourish-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/nourish/hosts/nourish-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nourish-hosts.yml
- group: build
  href: https://artifacts.apis.io/nourish/integrations/nourish-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/nourish-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/nourish/vendors/nourish-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nourish-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.nourish.com/faq-categories/contact-support
- group: operate
  title: ''
  type: StatusPage
  url: https://status.nourish.com/
- group: start
  title: ''
  type: SignUp
  url: https://signup.nourish.com
- group: docs
  title: ''
  type: Documentation
  url: https://dev.nourish.com/
- group: company
  title: ''
  type: Website
  url: https://www.nourish.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nourish.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nourish.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nourish.com/terms
- group: agent
  href: https://artifacts.apis.io/nourish/llms/nourish-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nourish-llms.txt
- group: auth
  href: https://artifacts.apis.io/nourish/security/nourish-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nourish-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/nourish/terms/nourish-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nourish-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nourish/privacy/nourish-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nourish-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nourish/eligibility/nourish-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nourish-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nourish/ai-preferences/nourish-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nourish-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nourish/data-license/nourish-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nourish-data-license.yml
coverage:
  checked: '2026-12-10'
  detail: No public developer API is offered; attempts to fetch OpenAPI spec at https://api.nourish.com/openapi.json returned no response.
  evidence:
  - status: no-response
    url: https://api.nourish.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-07-17'
description: Nourish is a virtual nutrition-counseling telehealth platform that connects patients with Registered Dietitian Nutritionists (RDNs) through insurance-covered video appointments in all 50 states. Its network of more than 10,000 dietitians supports conditions including diabetes, eating disorders, heart health, and gut health, and a companion mobile app handles meal and goal tracking, secure messaging, lab-work review, and between-session support. Nourish verifies insurance and submits claims on the patient's behalf, with the company reporting that 94% of patients pay $0 out of pocket. Backed by Index Ventures, Menlo Ventures, and Susa Ventures, the company raised a $100M Series C. Nourish exposes a consumer marketing and patient-app surface only; no public developer API, SDKs, or API documentation are published at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/nourish.png
layout: provider
modified: '2026-07-20'
name: Nourish
nav: Providers
network: true
overview: 'Nourish is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Nutrition, Dietitian, and Telehealth.


  Nourish''s developer surface includes support, signup flow, documentation, engineering blog, and 14 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 20.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.42
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 19.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nourish/nourish-2026-08-07T185552.png
security:
- kind: domain-security
  name: Nourish Domain Security
  slug: nourish-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nourish
tags:
- Company
- Healthcare
- Nutrition
- Dietitian
- Telehealth
- Digital Health
- Insurance
- Wellness
website: https://www.nourish.com/
---
