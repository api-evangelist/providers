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
  href: https://artifacts.apis.io/ixl/security/ixl-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ixl-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ixl/security/ixl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ixl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ixl.com
- group: other
  title: ''
  type: ForFamilies
  url: https://www.ixl.com/membership/family
- group: other
  title: ''
  type: ForTeachers
  url: https://www.ixl.com/membership/teachers
- group: other
  title: ''
  type: ForSchools
  url: https://www.ixl.com/membership/schools
- group: other
  title: ''
  type: ForAdministrators
  url: https://www.ixl.com/membership/administrators
- group: build
  title: ''
  type: TechIntegration
  url: https://www.ixl.com/membership/administrators/tech-integration
- group: other
  title: ''
  type: Diagnostic
  url: https://www.ixl.com/inspiration/diagnostic
- group: agent
  title: ''
  type: SkillPlans
  url: https://www.ixl.com/standards
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ixl.com/membership/family/pricing
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.ixl.com/help-center
- group: other
  title: ''
  type: ClassLinkRostering
  url: https://www.ixl.com/materials/us/integration/Auto-rostering_with_ClassLink_on_IXL.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ixl.com/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ixl.com/termsofservice
- group: company
  title: ''
  type: AboutUs
  url: https://www.ixl.com/company
- group: company
  title: ''
  type: Careers
  url: https://www.ixl.com/company/careers
- group: company
  title: ''
  type: Blog
  url: https://blog.ixl.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ixl-learning
- group: company
  title: ''
  type: Twitter
  url: https://x.com/ixllearning
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/IXLlearning
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/ixllearning
- group: operate
  title: ''
  type: Support
  url: https://www.ixl.com/help-center/contact
- group: commercial
  href: https://artifacts.apis.io/ixl/terms/ixl-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ixl-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ixl/eligibility/ixl-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ixl-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ixl/ai-preferences/ixl-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ixl-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ixl/data-license/ixl-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ixl-data-license.yml
created: '2026-05-23'
description: 'IXL Learning is a K-12 personalized practice platform with 17,000+ skills across Math, Language Arts, Science, Social Studies, and Spanish, plus the IXL Real-Time Diagnostic and skill recommendations. IXL is sold primarily as a SaaS subscription to families, teachers, schools, and districts. Its integration surface is school-rostering and SSO, not a public developer API: IXL supports Clever (SSO + rostering), ClassLink (SSO + OneRoster auto-rostering), OneRoster CSV/REST, LTI, Google Classroom, and SAML SSO for district deployments. There is no public REST API portal, no published OpenAPI, and no partner developer program.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ixl.png
layout: provider
modified: '2026-09-16'
name: IXL Learning
nav: Providers
network: true
overview: 'IXL Learning is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, K-12, Math, Language Arts, and Science.


  IXL Learning''s developer surface includes pricing, engineering blog, YouTube channel, support, and 23 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.86
      facet: regulatory
      mean: 18.4
      score: 24.1
      weight: 0.15
    base: 14.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.55
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 15.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ixl/ixl-2026-06-20T183642.png
security:
- kind: domain-security
  name: IXL Learning Domain Security
  slug: ixl-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: IXL Learning Vulnerability Disclosure
  slug: ixl-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: ixl
tags:
- Education
- K-12
- Math
- Language Arts
- Science
- Social Studies
- Spanish
- Diagnostics
- Rostering
- SSO
- Identity Federation
- Assessment
website: https://www.ixl.com
---
