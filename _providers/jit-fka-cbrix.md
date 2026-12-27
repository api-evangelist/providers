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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Jit REST API for programmatic access to security findings, artifacts (SBOM, scan results), teams, plans, policies, workflows, integrations, billing metrics, and on-demand scan execution. Authenticates
  name: Jit API
  slug: jit-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.jit.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.jit.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jit.io/docs/about-jit
- group: docs
  title: ''
  type: APIReference
  url: https://docs.jit.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jit.io/docs/welcome-to-onboarding
- group: company
  title: ''
  type: Blog
  url: https://www.jit.io/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jitsecurity
- group: start
  title: ''
  type: SignUp
  url: https://platform.jit.io/
- group: start
  title: ''
  type: Login
  url: https://platform.jit.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jit.io/legal/terms/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jit.io/legal/terms/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jit.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.jit.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.jit.io/
- group: auth
  href: https://artifacts.apis.io/jit-fka-cbrix/authentication/jit-fka-cbrix-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jit-fka-cbrix-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jit-fka-cbrix/scopes/jit-fka-cbrix-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jit-fka-cbrix-scopes.yml
- group: agent
  href: https://artifacts.apis.io/jit-fka-cbrix/well-known/jit-fka-cbrix-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jit-fka-cbrix-well-known.yml
- group: agent
  href: https://artifacts.apis.io/jit-fka-cbrix/llms/jit-fka-cbrix-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jit-fka-cbrix-llms.txt
- group: agent
  href: https://artifacts.apis.io/jit-fka-cbrix/mcp/jit-fka-cbrix-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/jit-fka-cbrix-mcp.yml
- group: design
  href: https://artifacts.apis.io/jit-fka-cbrix/lifecycle/jit-fka-cbrix-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jit-fka-cbrix-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/jit-fka-cbrix/conformance/jit-fka-cbrix-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jit-fka-cbrix-conformance.yml
- group: design
  href: https://artifacts.apis.io/jit-fka-cbrix/conventions/jit-fka-cbrix-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jit-fka-cbrix-conventions.yml
- group: auth
  href: https://artifacts.apis.io/jit-fka-cbrix/security/jit-fka-cbrix-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jit-fka-cbrix-domain-security.yml
created: '2026-07-17'
description: Jit is an AI-powered Application Security Posture Management (ASPM) and DevSecOps orchestration platform for modern engineering teams. It unifies open-source and proprietary security scanners (Semgrep, Prowler, KICS, OWASP ZAP, Trivy, npm-audit, Wiz and more) behind one control plane, correlates their signals, prioritizes findings by policy, and drives fix-focused remediation directly in the developer workflow. Jit exposes a REST API at api.jit.io with OAuth2 client-credentials (JWT bearer) authentication and a fine-grained jit.* permission model covering findings, artifacts, teams, plans, policies, workflows, integrations, and scan execution. Formerly Cbrix, Jit is backed by Insight Partners and integrates across GitHub, GitLab, Bitbucket, Azure DevOps, AWS, GCP, and Azure.
image: https://cdn.prod.website-files.com/61e3cab9aff0501e51b0bd77/67fe6ccbc18c587b9d9b93bf_og.webp
layout: provider
modified: '2026-07-19'
name: Jit (fka Cbrix)
nav: Providers
network: true
overview: 'Jit (fka Cbrix) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Application Security, DevSecOps, and ASPM.


  Jit (fka Cbrix)''s developer surface includes documentation, API reference, getting-started guide, engineering blog, signup flow, authentication, and 17 more developer resources.'
random_paper: 19
scopes:
- name: Jit (fka Cbrix) Scopes
  scope_count: 0
  slug: jit-fka-cbrix-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    base: 24.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.26
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 35.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 27.3
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jit-fka-cbrix/jit-fka-cbrix-2026-07-25T223206.png
security:
- kind: authentication
  name: Jit (fka Cbrix) Authentication
  slug: jit-fka-cbrix-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Jit (fka Cbrix) Domain Security
  slug: jit-fka-cbrix-domain-security
  summary_line: DMARC
- kind: trust-center
  name: Jit (fka Cbrix) Trust Center
  slug: jit-fka-cbrix-trust-center
  summary_line: SOC 2 Type 2
slug: jit-fka-cbrix
tags:
- Company
- Cybersecurity
- Application Security
- DevSecOps
- ASPM
- Security
- Vulnerability Management
website: https://www.jit.io/
---
