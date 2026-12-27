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
  band: human-only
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Client-side JavaScript API for embedding interactive Desmos calculators (Graphing, 3D, Geometry, Scientific, Four-Function) into web pages and apps, controlled through a browser object model.
  name: Desmos API
  slug: desmos-api
artifact_total: 3
common:
- group: other
  title: Amplify
  type: ParentCompany
  url: https://apis.io/providers/amplify/
- group: company
  title: ''
  type: Website
  url: https://www.desmos.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.desmos.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.desmos.com/api/v1.12/docs/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.desmos.com/api/v1.12/docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.desmos.com/api/v1.12/docs/index.html
- group: start
  title: ''
  type: SignUp
  url: https://www.desmos.com/my-api
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.desmos.com/api/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.desmos.com
- group: operate
  href: https://artifacts.apis.io/desmos/lifecycle/desmos-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/desmos-lifecycle.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.desmos.com/api-terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.desmos.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.desmos.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/desmosinc
- group: design
  href: https://artifacts.apis.io/desmos/components/desmos-components.yml
  title: ''
  type: Components
  url: components/desmos-components.yml
- group: auth
  href: https://artifacts.apis.io/desmos/authentication/desmos-authentication.yml
  title: ''
  type: Authentication
  url: authentication/desmos-authentication.yml
- group: start
  href: https://artifacts.apis.io/desmos/sandbox/desmos-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/desmos-sandbox.yml
- group: design
  href: https://artifacts.apis.io/desmos/lifecycle/desmos-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/desmos-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/desmos/security/desmos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/desmos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/desmos/llms/desmos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/desmos-llms.txt
- group: commercial
  href: https://artifacts.apis.io/desmos/terms/desmos-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/desmos-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/desmos/privacy/desmos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/desmos-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/desmos/eligibility/desmos-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/desmos-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/desmos/data-license/desmos-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/desmos-data-license.yml
created: '2026-07-17'
description: Desmos (Desmos Studio PBC) is the dead-simple way to embed rich, interactive math into a web page or web app. Its developer product is not a REST API but a client-side JavaScript library that mounts embeddable calculators — a full-featured Graphing Calculator, a 3D Calculator, and Geometry, Scientific, and Four-Function calculators — controlled through a browser object model (expressions, graph state, screenshots, and events). The API loads via a single versioned script include and authenticates with an API key passed as a URL parameter. Founded in 2011 by Eli Luberoff and originally backed by GV, the world-renowned Desmos calculators now operate as an independent public benefit corporation and remain free to all, while the Desmos curriculum business was acquired by Amplify in 2022.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/desmos.png
layout: provider
modified: '2026-07-18'
name: Desmos
nav: Providers
network: true
overview: 'Desmos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, Mathematics, and Graphing Calculator.


  Desmos'' developer surface includes documentation, API reference, getting-started guide, signup flow, changelog, engineering blog, authentication, and 17 more developer resources.'
random_paper: 11
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 18.4
      score: 14.1
      weight: 0.15
    base: 31.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.33
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 31.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/desmos/desmos-2026-07-25T211755.png
security:
- kind: authentication
  name: Desmos Authentication
  slug: desmos-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Desmos Domain Security
  slug: desmos-domain-security
  summary_line: TLSv1.3 · DMARC
slug: desmos
tags:
- Company
- Consumer
- Education
- Mathematics
- Graphing Calculator
- Embeddable
- JavaScript
- EdTech
- Data Visualization
website: https://www.desmos.com
---
