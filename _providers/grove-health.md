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
- group: auth
  href: https://artifacts.apis.io/grove-health/security/grove-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grove-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.grovemedical.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.grovemedical.com/default.aspx?Page=New%20Shopper
- group: start
  title: ''
  type: Login
  url: https://www.grovemedical.com/Default.aspx?Page=Logon
- group: operate
  title: ''
  type: Support
  url: https://www.grovemedical.com/?page=customer&file=customer/grmein/customerpages/Resources/Help.htm
- group: company
  title: ''
  type: Blog
  url: https://grovemedical.wordpress.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.grovemedical.com/?page=customer&file=customer/grmein/customerpages/Terms_Conditions.htm
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.grovemedical.com/?page=customer&file=customer/grmein/customerpages/Privacy_Statement.htm
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/grove-medical-inc./
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/GroveMed
- group: commercial
  href: https://artifacts.apis.io/grove-health/terms/grove-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grove-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grove-health/privacy/grove-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grove-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grove-health/eligibility/grove-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grove-health-eligibility.yml
created: '2026-07-17'
description: Grove Health (Grove Medical Inc.) is a North American B2B healthcare supplies distributor operating an online catalog covering medical equipment and consumables, including nursing supplies, diagnostics, wound care, incontinence products, examination gloves, respiratory equipment, and related healthcare items. The company serves healthcare facilities and providers through a self-service e-commerce storefront. It has been backed by General Catalyst since 2021. No public API, developer program, or machine-readable interface was found during enrichment; this profile captures the company identity and its public web surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/grove-health.png
layout: provider
modified: '2026-07-20'
name: Grove Health
nav: Providers
network: true
overview: 'Grove Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Supplies, Distribution, and E-Commerce.


  Grove Health''s developer surface includes signup flow, support, engineering blog, and 10 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 13.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.24
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance: null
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
screenshot: https://apis.io/screenshots/grove-health/grove-health-2026-07-25T220355.png
security:
- kind: domain-security
  name: Grove Health Domain Security
  slug: grove-health-domain-security
  summary_line: TLSv1.2 · DMARC
slug: grove-health
tags:
- Company
- Healthcare
- Medical Supplies
- Distribution
- E-Commerce
- Medical Equipment
- B2B
website: https://www.grovemedical.com/
---
