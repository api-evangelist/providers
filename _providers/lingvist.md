---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The OAuth 2.0 protected API behind the Lingvist learning platform. Lingvist publishes no reference documentation for it; the authorization, token and user-profile endpoints are documented in Lingvist'
  name: Lingvist Learn API
  slug: learn-api
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://lingvist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://lingvist.com/help/
- group: operate
  title: ''
  type: Support
  url: https://lingvist.com/help/
- group: company
  title: ''
  type: Blog
  url: https://lingvist.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://lingvist.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://learn.lingvist.com/#register
- group: start
  title: ''
  type: Login
  url: https://learn.lingvist.com/#signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lingvist.com/tos/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lingvist.com/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lingvist
- group: company
  title: ''
  type: About
  url: https://lingvist.com/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://lingvist.com/contact/
- group: auth
  href: https://artifacts.apis.io/lingvist/authentication/lingvist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lingvist-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lingvist/scopes/lingvist-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lingvist-scopes.yml
- group: design
  href: https://artifacts.apis.io/lingvist/errors/lingvist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lingvist-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lingvist/conventions/lingvist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lingvist-conventions.yml
- group: design
  href: https://artifacts.apis.io/lingvist/lifecycle/lingvist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lingvist-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lingvist/conformance/lingvist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lingvist-conformance.yml
- group: build
  href: https://artifacts.apis.io/lingvist/packages/lingvist-packages.yml
  title: ''
  type: Packages
  url: packages/lingvist-packages.yml
- group: agent
  href: https://artifacts.apis.io/lingvist/llms/lingvist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lingvist-llms.txt
- group: auth
  href: https://artifacts.apis.io/lingvist/security/lingvist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lingvist-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/lingvist/terms/lingvist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lingvist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lingvist/privacy/lingvist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lingvist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lingvist/eligibility/lingvist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lingvist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lingvist/ai-preferences/lingvist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lingvist-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lingvist/data-license/lingvist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lingvist-data-license.yml
created: '2026-07-17'
description: Lingvist is an Estonian education technology company building an AI-powered language-learning platform that uses machine learning, language statistics and spaced repetition to teach the vocabulary a learner actually needs. It was founded by Mait Müntel, a physicist who worked on the Higgs boson discovery team at CERN and built the first prototype to teach himself French. Lingvist maps each learner's knowledge in real time and adapts course material to them individually, offering 60+ courses across 15+ languages, a Custom Decks feature that turns a learner's own words or texts into a course, and a Lingvist for Business offering. Lingvist does not operate a public, self-serve API program - no developer portal, API reference or machine-readable specification is published. It does run an OAuth 2.0 protected API at api.lingvist.com whose endpoints are publicly documented only through Lingvist's own open-source NodeBB single-sign-on plugin, with client credentials arranged directly
  with Lingvist rather than self-registered.
image: https://lingvist.com/assets/images/resized/1200/lingvist.jpg
layout: provider
modified: '2026-07-19'
name: Lingvist
nav: Providers
network: true
overview: 'Lingvist is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Language Learning, EdTech, and Artificial Intelligence.


  Lingvist''s developer surface includes documentation, support, engineering blog, pricing, signup flow, authentication, and 20 more developer resources.'
random_paper: 0
scopes:
- name: Lingvist Scopes
  scope_count: 1
  slug: lingvist-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 18.4
      score: 28.1
      weight: 0.15
    base: 24.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 45.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 26.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lingvist/lingvist-2026-07-25T225247.png
security:
- kind: authentication
  name: Lingvist Authentication
  slug: lingvist-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Lingvist Domain Security
  slug: lingvist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lingvist
tags:
- Company
- Education
- Language Learning
- EdTech
- Artificial Intelligence
- Machine Learning
- Spaced Repetition
- Mobile
- Estonia
- Consumer
website: https://lingvist.com/
---
