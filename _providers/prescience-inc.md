---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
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
  title: ''
  type: Pricing
  url: https://www.getprescience.com/smbs
- group: commercial
  href: https://artifacts.apis.io/prescience-inc/plans/prescience-inc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/prescience-inc-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/prescience-inc/security/prescience-inc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prescience-inc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getprescience.com
- group: company
  title: ''
  type: About
  url: https://www.getprescience.com/about
- group: company
  title: ''
  type: Careers
  url: https://careers.getprescience.com
- group: start
  title: ''
  type: SignUp
  url: https://www.getprescience.com/get-started
- group: start
  title: ''
  type: Login
  url: https://www.getprescience.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getprescience.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getprescience.com/privacy
- group: auth
  title: ''
  type: Compliance
  url: https://www.getprescience.com/privacy#soc-2
- group: commercial
  href: https://artifacts.apis.io/prescience-inc/terms/prescience-inc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/prescience-inc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/prescience-inc/privacy/prescience-inc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/prescience-inc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/prescience-inc/compliance/prescience-inc-compliance.yml
  title: ''
  type: Attestations
  url: compliance/prescience-inc-compliance.yml
- group: other
  href: https://artifacts.apis.io/prescience-inc/eligibility/prescience-inc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/prescience-inc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/prescience-inc/ai-preferences/prescience-inc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/prescience-inc-ai-preferences.yml
created: '2026-07-17'
description: Prescience, Inc. is a Y Combinator (Summer 2026) health benefits platform for employers, building "healthcare for the age of abundant intelligence." It uses machine-learning underwriting to design custom, largely self-insured health plans that aim to cut employer healthcare spend 20-50% versus traditional PEO and insurer plans, pairing $0-deductible coverage, included GLP-1 medications, wearables, and a 24/7 AI Care Companion for members. The company sells to employers, private-equity portfolios, and providers, and publicly attests to SOC 2 and HIPAA compliance. As of this profile it exposes a marketing and member/employer web application only - no public API, developer portal, SDKs, MCP server, or machine-readable specification was found.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/prescience-inc.png
layout: provider
modified: '2026-07-20'
name: Prescience
nav: Providers
network: true
overview: 'Prescience is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Insurance, Employee Benefits, and Insurance.


  Prescience''s developer surface includes pricing, signup flow, and 14 more developer resources.'
plans:
- name: Prescience Plans Pricing
  plan_count: 1
  slug: prescience-inc-plans-pricing
random_paper: 16
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.41
      facet: regulatory
      mean: 16.6
      score: 13.9
      weight: 0.15
    base: 20.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.46
  coverage:
    artifact_dirs: 10
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/prescience-inc/prescience-inc-2026-09-02T151940.png
security:
- kind: domain-security
  name: Prescience Domain Security
  slug: prescience-inc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: prescience-inc
tags:
- Company
- Healthcare
- Health Insurance
- Employee Benefits
- Insurance
- Artificial Intelligence
- Machine Learning
- Startups
- Y Combinator
website: https://www.getprescience.com
---
