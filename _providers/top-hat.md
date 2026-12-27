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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://tophat.com
- group: company
  title: ''
  type: Blog
  url: https://tophat.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://tophat.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://support.tophat.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.tophat.com/register/
- group: start
  title: ''
  type: Login
  url: https://app.tophat.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tophat
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tophat.com/company/legal/user-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tophat.com/company/legal/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tophat.com/
- group: auth
  title: ''
  type: Security
  url: https://tophat.com/company/security/
- group: auth
  title: ''
  type: Compliance
  url: https://tophat.com/company/security/
- group: auth
  href: https://artifacts.apis.io/top-hat/security/top-hat-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/top-hat-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/top-hat/security/top-hat-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/top-hat-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/top-hat/security/top-hat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/top-hat-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/top-hat/terms/top-hat-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/top-hat-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/top-hat/privacy/top-hat-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/top-hat-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/top-hat/compliance/top-hat-compliance.yml
  title: ''
  type: Attestations
  url: compliance/top-hat-compliance.yml
- group: other
  href: https://artifacts.apis.io/top-hat/eligibility/top-hat-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/top-hat-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/top-hat/ai-preferences/top-hat-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/top-hat-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/top-hat/data-license/top-hat-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/top-hat-data-license.yml
created: '2026-07-17'
description: Top Hat is an interactive learning platform for higher education, used by instructors and students at colleges and universities to run more engaging courses. It combines in-class polling, quizzes, attendance, and discussions with interactive digital textbooks and courseware, assessments and grading, and AI-powered teaching and study assistance, all running on students' own devices and integrating with campus LMS platforms. Founded in 2009 and headquartered in Toronto, Top Hat is backed by Emergence Capital, Uncork Capital, Union Square Ventures, and Version One Ventures. Top Hat does not currently publish a public developer API or developer portal; this API Evangelist profile captures its public web, security, trust, and status surface.
image: https://tophat.com/wp-content/uploads/Top_Hat_meta_default.png
layout: provider
modified: '2026-07-21'
name: Top Hat
nav: Providers
network: true
overview: 'Top Hat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, Education, Higher Education, and LMS.


  Top Hat''s developer surface includes engineering blog, pricing, support, signup flow, and 17 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 18.4
      score: 27.6
      weight: 0.15
    base: 23.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.94
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 24.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/top-hat/top-hat-2026-09-02T163917.png
security:
- kind: domain-security
  name: Top Hat Domain Security
  slug: top-hat-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Top Hat Vulnerability Disclosure
  slug: top-hat-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Top Hat Trust Center
  slug: top-hat-trust-center
  summary_line: ISO 27001, FIPS 140
slug: top-hat
tags:
- Company
- EdTech
- Education
- Higher Education
- LMS
- Student Engagement
- Interactive Learning
- Courseware
- Assessment
website: https://tophat.com
---
