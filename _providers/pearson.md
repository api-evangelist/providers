---
access_model:
  confidence: medium
  label: Requires approval
  onboarding: approval
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Pearson's named API program. Historically served the LearningStudio RESTful Course APIs, the SOAP SIS APIs, an eventing surface and a Financial Times Education API via api.pearson.com. The platform wa
  name: Pearson Developers Network
  slug: pearson-developers-network
- description: The integration surface Pearson VUE offers test owners for candidate registration, scheduling and results delivery. ws.pearsonvue.com resolves and is a live Azure API Management gateway, answering unk
  name: Pearson VUE Web Services
  slug: pearson-vue-web-services
artifact_total: 8
common:
- group: auth
  href: https://artifacts.apis.io/pearson/security/pearson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pearson-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pearson/well-known/pearson-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pearson-well-known.yml
- group: auth
  href: https://artifacts.apis.io/pearson/authentication/pearson-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pearson-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pearson/scopes/pearson-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pearson-scopes.yml
- group: design
  href: https://artifacts.apis.io/pearson/conformance/pearson-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pearson-conformance.yml
- group: design
  href: https://artifacts.apis.io/pearson/lifecycle/pearson-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pearson-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pearson.com/
- group: auth
  href: https://artifacts.apis.io/pearson/security/pearson-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pearson-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.pearson.com/en-us/legal-information/our-policies/responsible-security-disclosure-policy.html
- group: build
  href: https://artifacts.apis.io/pearson/packages/pearson-packages.yml
  title: ''
  type: Packages
  url: packages/pearson-packages.yml
- group: agent
  href: https://artifacts.apis.io/pearson/llms/pearson-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pearson-llms.txt
- group: commercial
  href: https://artifacts.apis.io/pearson/plans/pearson-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pearson-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pearson/rate-limits/pearson-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pearson-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.pearson.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.pearson.com/en-us/higher-education/educators/digital-learning-platforms/lms-integration-services.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/PearsonDevelopersNetwork
- group: operate
  title: ''
  type: Support
  url: https://support.pearson.com/
- group: company
  title: ''
  type: Blog
  url: https://www.pearson.com/en-us/higher-education/insights-and-events/teaching-and-learning-blog.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pearson.com/en-us/legal-information/terms-of-use.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pearson.com/en-us/legal-information/privacy-policy.html
- group: start
  title: ''
  type: Login
  url: https://developer.pearson.com/login
- group: company
  title: ''
  type: Website
  url: https://www.pearson.com/
- group: commercial
  href: https://artifacts.apis.io/pearson/terms/pearson-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pearson-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pearson/privacy/pearson-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pearson-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pearson/eligibility/pearson-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pearson-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pearson/ai-preferences/pearson-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pearson-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pearson/data-license/pearson-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pearson-data-license.yml
coverage:
  checked: '2026-09-13'
  detail: Every path on developer.pearson.com — the Pearson Developers Network, including the LearningStudio API reference, the available-APIs index and the authentication guide — answers HTTP 401 and SAML-redirects into Pearson's corporate Entra ID tenant and a Salesforce Experience Cloud community, while the program's gateway api.pearson.com returns 403 "We apologize, you have reached a service that has been moved."
  evidence:
  - status: 401
    url: https://developer.pearson.com/learningstudio/available-apis
  - status: 401
    url: https://developer.pearson.com/openapi.json
  - status: 403
    url: https://api.pearson.com/openapi.json
  - status: 500
    url: https://ws.pearsonvue.com/
  - status: 200
    url: https://developer.pearson.com/.well-known/openid-configuration
  reason: partner-login
  state: gated
created: '2026-09-13'
description: 'Pearson plc is the world''s largest learning company, operating courseware and assessment platforms (MyLab, Mastering, Revel, Pearson+, Learning Catalytics), UK and international qualifications (Edexcel, BTEC), clinical and school assessment businesses, Pearson Virtual Schools, English language learning, and Pearson VUE, the computer-based certification and licensure testing network. Pearson once ran a substantial public API program — the Pearson Developers Network, with RESTful LearningStudio Course APIs, SOAP SIS APIs, an eventing surface and first-party client libraries in five languages. That program is retired and closed: LearningStudio ended in 2018, eCollege shut down in 2023, api.pearson.com answers "service that has been moved", and developer.pearson.com returns 401 behind a Salesforce community. What remains public is an OIDC discovery document, a live status page, a security disclosure policy, LTI 1.3 guidance, and three retired SIS WSDLs.'
image: https://www.pearson.com/media_11f626a45563a855db4c129c4851356069ff52ec8.png?width=1200&format=pjpg&optimize=medium
layout: provider
modified: '2026-09-13'
name: Pearson
nav: Providers
network: true
overview: 'Pearson is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Learning, Assessment, Certification, and Publishing.


  Pearson''s developer surface includes authentication, documentation, support, engineering blog, and 23 more developer resources.'
plans:
- name: Pearson Plans Pricing
  plan_count: 0
  slug: pearson-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Pearson Rate Limits
  slug: pearson-rate-limits
scopes:
- name: Pearson Scopes
  scope_count: 36
  slug: pearson-scopes
  summary_line: 36 scopes
score:
  band: thin
  composite: 38.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.27
      facet: regulatory
      mean: 18.4
      score: 40.2
      weight: 0.15
    base: 35.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 28.6
    developer_ergonomics: 37.2
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 38.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pearson/pearson-2026-10-11T112426.png
security:
- kind: authentication
  name: Pearson Authentication
  slug: pearson-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Pearson Domain Security
  slug: pearson-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pearson Vulnerability Disclosure
  slug: pearson-vulnerability-disclosure
  summary_line: Hackerone
slug: pearson
tags:
- Education
- Learning
- Assessment
- Certification
- Publishing
- EdTech
- Qualifications
- Testing
- LMS
- Workforce Skills
website: https://www.pearson.com/
---
