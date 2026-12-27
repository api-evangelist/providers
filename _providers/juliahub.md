---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to the JuliaHub platform — jobs, datasets, applications, projects, and package registries — via the official JuliaHub.jl Julia client and the jh CLI, authenticated with OAuth2 / Op
  name: JuliaHub Platform API
  slug: juliahub-platform-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://juliahub.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://juliahub.com/products/juliahub
- group: docs
  title: ''
  type: Documentation
  url: https://docs.juliahub.com
- group: docs
  title: ''
  type: APIReference
  url: https://help.juliahub.com/julia-api/stable/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.juliahub.com/julia-api/stable/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.juliahub.com
- group: operate
  title: ''
  type: Support
  url: https://juliahub.com/company/contact-us
- group: company
  title: ''
  type: Blog
  url: https://juliahub.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JuliaComputing
- group: commercial
  title: ''
  type: Pricing
  url: https://juliahub.com/pricing/juliahub
- group: start
  title: ''
  type: SignUp
  url: https://juliahub.com/ui/Register
- group: start
  title: ''
  type: Login
  url: https://juliahub.com/ui/Login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://juliahub.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://juliahub.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/juliahub/authentication/juliahub-authentication.yml
  title: ''
  type: Authentication
  url: authentication/juliahub-authentication.yml
- group: auth
  href: https://artifacts.apis.io/juliahub/scopes/juliahub-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/juliahub-scopes.yml
- group: agent
  href: https://artifacts.apis.io/juliahub/well-known/juliahub-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/juliahub-well-known.yml
- group: build
  href: https://artifacts.apis.io/juliahub/packages/juliahub-packages.yml
  title: ''
  type: Packages
  url: packages/juliahub-packages.yml
- group: build
  href: https://artifacts.apis.io/juliahub/packages/juliahub-packages.yml
  title: ''
  type: SDKs
  url: packages/juliahub-packages.yml
- group: build
  href: https://artifacts.apis.io/juliahub/cli/juliahub-cli.yml
  title: ''
  type: CLI
  url: cli/juliahub-cli.yml
- group: operate
  href: https://artifacts.apis.io/juliahub/changelog/juliahub-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/juliahub-changelog.yml
- group: design
  href: https://artifacts.apis.io/juliahub/conformance/juliahub-conformance.yml
  title: ''
  type: Conformance
  url: conformance/juliahub-conformance.yml
- group: design
  href: https://artifacts.apis.io/juliahub/conventions/juliahub-conventions.yml
  title: ''
  type: Conventions
  url: conventions/juliahub-conventions.yml
- group: agent
  href: https://artifacts.apis.io/juliahub/llms/juliahub-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juliahub-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://trust.juliahub.com/
- group: auth
  href: https://artifacts.apis.io/juliahub/security/juliahub-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/juliahub-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/juliahub/security/juliahub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juliahub-domain-security.yml
- group: other
  href: https://artifacts.apis.io/juliahub/privacy/juliahub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/juliahub-privacy-policy.yml
created: '2026-07-17'
description: JuliaHub is the company behind the Julia programming language, offering a cloud platform for large-scale, reproducible Julia computing — batch jobs, dataset management, application hosting, and a private package server — alongside modeling and simulation products (Dyad / JuliaSim) and pharmaceutical modeling (Pumas). The JuliaHub platform is accessed programmatically via the official JuliaHub.jl Julia client and the `jh` command-line interface, authenticated with OpenID Connect / OAuth2 (device flow) through a Dex identity provider.
image: https://framerusercontent.com/images/6SuSTR7C9szjs3GPdl4LbMOEM.webp
layout: provider
modified: '2026-07-19'
name: Juliahub
nav: Providers
network: true
overview: 'Juliahub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Julia, Scientific Computing, Cloud Computing, Modeling and Simulation, and High Performance Computing.


  Juliahub''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 21 more developer resources.'
random_paper: 12
scopes:
- name: Juliahub Scopes
  scope_count: 5
  slug: juliahub-scopes
  summary_line: 5 scopes · deviceCode/authorizationCode
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.12
      facet: regulatory
      mean: 15.1
      score: 35.9
      weight: 0.15
    base: 32.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.54
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 53.5
    discoverability: 64.3
    operational_transparency: 19.0
  previous_composite: 35.5
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juliahub/juliahub-2026-07-25T223308.png
security:
- kind: authentication
  name: Juliahub Authentication
  slug: juliahub-authentication
  summary_line: oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Juliahub Domain Security
  slug: juliahub-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Juliahub Trust Center
  slug: juliahub-trust-center
  summary_line: SOC 2, PCI DSS, GDPR, CCPA
slug: juliahub
tags:
- Julia
- Scientific Computing
- Cloud Computing
- Modeling and Simulation
- High Performance Computing
- Data Science
- Developer Tools
- Package Registry
- Company
website: https://juliahub.com
---
