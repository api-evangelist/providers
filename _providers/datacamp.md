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
    agent_skills: partial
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
    markdown_negotiation: true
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
  score: 3.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://datacamp.com/
- group: operate
  title: ''
  type: Support
  url: https://support.datacamp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.datacamp.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/datacamp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.datacamp.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.datacamp.com/users/sign_up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.datacamp.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.datacamp.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.datacamp.com/security/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/datacamp/security/datacamp-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datacamp-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datacamp/security/datacamp-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/datacamp-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.datacamp.com/
- group: auth
  href: https://artifacts.apis.io/datacamp/security/datacamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datacamp-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/datacamp/terms/datacamp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/datacamp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/datacamp/privacy/datacamp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/datacamp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/datacamp/compliance/datacamp-compliance.yml
  title: ''
  type: Attestations
  url: compliance/datacamp-compliance.yml
- group: other
  href: https://artifacts.apis.io/datacamp/eligibility/datacamp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/datacamp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/datacamp/ai-preferences/datacamp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/datacamp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/datacamp/data-license/datacamp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/datacamp-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/datacamp/files-software-development-claude-code
created: '2026-07-17'
description: DataCamp is an online learning platform (DataCamp, Inc.) for building data and AI skills through interactive, browser-based courses, guided projects, skill/career tracks, assessments, and certifications across Python, R, SQL, spreadsheets, Power BI, Tableau, Git, and generative AI. Learners write and run real code in the browser with instant feedback. DataCamp for Business adds team management, learning analytics, SSO/SAML, and user provisioning for organizations upskilling their workforce. DataCamp does not publish a public developer REST API; this profile is maintained as an API Evangelist network company record. Individual plans are Basic (free), Premium, and Teams.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/datacamp.png
layout: provider
modified: '2026-07-18'
name: DataCamp
nav: Providers
network: true
overview: 'DataCamp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Science, Education, E-Learning, and Online Courses.


  DataCamp''s developer surface includes support, engineering blog, pricing, signup flow, and 16 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 24.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.25
      facet: regulatory
      mean: 18.4
      score: 26.7
      weight: 0.15
    base: 23.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.92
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
    developer_ergonomics: 13.3
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 24.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datacamp/datacamp-2026-07-25T211302.png
security:
- kind: domain-security
  name: DataCamp Domain Security
  slug: datacamp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: DataCamp Vulnerability Disclosure
  slug: datacamp-vulnerability-disclosure
  summary_line: disclosure policy published
- kind: trust-center
  name: DataCamp Trust Center
  slug: datacamp-trust-center
  summary_line: ISO 27001
slug: datacamp
tags:
- Company
- Data Science
- Education
- E-Learning
- Online Courses
- Data Analytics
- Python
- R
- SQL
- EdTech
- Upskilling
- Artificial Intelligence
website: https://datacamp.com/
---
