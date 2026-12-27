---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    cli: na
    consent_identity: false
    delegated_identity: served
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The JuliaHub cloud platform for scientific and technical computing - hosted Julia compute, batch/job execution, datasets, and the Julia package registry. Accessed programmatically through the first-pa
  name: JuliaHub Platform
  slug: juliahub-platform
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/julia-computing/plans/julia-computing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/julia-computing-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.juliahub.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://help.juliahub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.juliahub.com/juliahub/stable/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.juliahub.com/juliahub-jl/stable/getting-started/
- group: company
  title: ''
  type: Blog
  url: https://juliahub.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://juliahub.com/pricing/juliahub
- group: start
  title: ''
  type: Login
  url: https://juliahub.com/ui/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://juliahub.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://juliahub.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/JuliaComputing
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.juliahub.com/
- group: auth
  href: https://artifacts.apis.io/julia-computing/security/julia-computing-trust-center.yml
  title: ''
  type: Compliance
  url: security/julia-computing-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/julia-computing/authentication/julia-computing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/julia-computing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/julia-computing/scopes/julia-computing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/julia-computing-scopes.yml
- group: agent
  href: https://artifacts.apis.io/julia-computing/well-known/julia-computing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/julia-computing-well-known.yml
- group: build
  href: https://artifacts.apis.io/julia-computing/packages/julia-computing-packages.yml
  title: ''
  type: Packages
  url: packages/julia-computing-packages.yml
- group: build
  href: https://artifacts.apis.io/julia-computing/packages/julia-computing-packages.yml
  title: ''
  type: SDKs
  url: packages/julia-computing-packages.yml
- group: design
  href: https://artifacts.apis.io/julia-computing/conformance/julia-computing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/julia-computing-conformance.yml
- group: auth
  href: https://artifacts.apis.io/julia-computing/security/julia-computing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/julia-computing-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/julia-computing/llms/julia-computing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/julia-computing-llms.txt
- group: other
  href: https://artifacts.apis.io/julia-computing/privacy/julia-computing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/julia-computing-privacy-policy.yml
created: '2026-07-17'
description: JuliaHub, Inc. (founded in 2015 as Julia Computing by the creators of the Julia programming language) develops the open-source Julia language and operates JuliaHub, a cloud platform for scientific and technical computing. JuliaHub provides hosted Julia compute, package hosting and the Julia package registry, notebooks, and large-scale batch/job execution. Its product portfolio includes JuliaHub (cloud compute), Dyad (equation-based modeling and simulation), Pumas (pharmaceutical modeling and simulation), and the Julia language itself, serving aerospace, pharma, industrials, government, and utilities. Programmatic access is provided through the first-party JuliaHub.jl Julia client and OpenID Connect (Dex) authentication.
image: https://avatars.githubusercontent.com/u/10258468?v=4
layout: provider
modified: '2026-07-19'
name: Julia Computing
nav: Providers
network: true
overview: 'Julia Computing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Julia, Scientific Computing, Modeling and Simulation, and High Performance Computing.


  Julia Computing''s developer surface includes documentation, getting-started guide, engineering blog, pricing, authentication, and 17 more developer resources.'
plans:
- name: Julia Computing Plans Pricing
  plan_count: 0
  slug: julia-computing-plans-pricing
random_paper: 0
scopes:
- name: Julia Computing Scopes
  scope_count: 5
  slug: julia-computing-scopes
  summary_line: 5 scopes · authorizationCode/deviceCode
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 12.1
      score: 27.3
      weight: 0.15
    base: 30.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.4
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 51.2
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 32.4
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/julia-computing/julia-computing-2026-07-25T223305.png
security:
- kind: authentication
  name: Julia Computing Authentication
  slug: julia-computing-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Julia Computing Domain Security
  slug: julia-computing-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Julia Computing Trust Center
  slug: julia-computing-trust-center
  summary_line: SOC 2, SOC 3, PCI DSS, GDPR, CCPA
slug: julia-computing
tags:
- Company
- Julia
- Scientific Computing
- Modeling and Simulation
- High Performance Computing
- Cloud Computing
- Data Science
- Programming Language
- Package Registry
- Machine Learning
- Pharma
website: https://www.juliahub.com/
---
