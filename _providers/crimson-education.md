---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 5.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The backend API behind the Crimson App student and mentor platform. There is no provider-published OpenAPI or public developer portal; the surface is documented and exercised through the first-party T
  name: Crimson App API
  slug: crimson-app-api
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.crimsoneducation.org/us
- group: company
  title: ''
  type: Blog
  url: https://www.crimsoneducation.org/us/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crimsoneducation.org/us/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crimson-education
- group: start
  title: ''
  type: Login
  url: https://app.crimsoneducation.org/
- group: company
  title: ''
  type: Careers
  url: https://jobs.crimsoneducation.org/
- group: build
  href: https://artifacts.apis.io/crimson-education/packages/crimson-education-packages.yml
  title: ''
  type: Packages
  url: packages/crimson-education-packages.yml
- group: build
  href: https://artifacts.apis.io/crimson-education/packages/crimson-education-packages.yml
  title: ''
  type: SDKs
  url: packages/crimson-education-packages.yml
- group: design
  href: https://artifacts.apis.io/crimson-education/components/crimson-education-components.yml
  title: ''
  type: Components
  url: components/crimson-education-components.yml
- group: auth
  href: https://artifacts.apis.io/crimson-education/authentication/crimson-education-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crimson-education-authentication.yml
- group: design
  href: https://artifacts.apis.io/crimson-education/conventions/crimson-education-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crimson-education-conventions.yml
- group: design
  href: https://artifacts.apis.io/crimson-education/errors/crimson-education-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crimson-education-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crimson-education/data-model/crimson-education-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crimson-education-data-model.yml
- group: design
  href: https://artifacts.apis.io/crimson-education/lifecycle/crimson-education-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crimson-education-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/crimson-education/changelog/crimson-education-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crimson-education-changelog.yml
- group: start
  href: https://artifacts.apis.io/crimson-education/sandbox/crimson-education-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crimson-education-sandbox.yml
- group: design
  href: https://artifacts.apis.io/crimson-education/conformance/crimson-education-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crimson-education-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crimson-education/well-known/crimson-education-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crimson-education-well-known.yml
- group: auth
  href: https://artifacts.apis.io/crimson-education/security/crimson-education-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crimson-education-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/crimson-education/llms/crimson-education-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crimson-education-llms.txt
- group: other
  href: https://artifacts.apis.io/crimson-education/privacy/crimson-education-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crimson-education-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crimson-education/codex-remote-skills
created: '2026-08-04'
description: Crimson Education is a multinational university admissions consultancy founded in Auckland, New Zealand in 2013 by Jamie Beaton, Fangzhou Jiang and Sharndre Kushor. It provides college-prep and admissions consulting for US, UK, EU and Australian universities, graduate and medical school admissions support, curriculum tutoring and extracurricular mentoring, and operates the Crimson Global Academy online high school alongside brands including MedView, Crimson MBA and Unfiltered. Its student and mentor experience runs on the Crimson App, whose backend REST and GraphQL surface is reached through a first-party TypeScript SDK published on npm as @crimson-education/sdk.
image: https://app.crimsoneducation.org/static/PWAConfig/crimsonApp/icons/icon-192x192.png
layout: provider
modified: '2026-08-04'
name: Crimson Education
nav: Providers
network: true
overview: 'Crimson Education is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, EdTech, Admissions, and Tutoring.


  Crimson Education''s developer surface includes engineering blog, authentication, changelog, sandbox, and 18 more developer resources.'
random_paper: 4
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.79
      facet: regulatory
      mean: 18.4
      score: 13.1
      weight: 0.15
    base: 20.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.25
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 33.0
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 19.2
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crimson-education/crimson-education-2026-10-11T185208.png
security:
- kind: authentication
  name: Crimson Education Authentication
  slug: crimson-education-authentication
  summary_line: http/apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Crimson Education Domain Security
  slug: crimson-education-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: crimson-education
tags:
- Company
- Education
- EdTech
- Admissions
- Tutoring
- Students
- E-Learning
- Mentoring
website: https://www.crimsoneducation.org/us
---
