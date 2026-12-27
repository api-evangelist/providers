---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public management API for the Maverics platform, automated with confidential OAuth 2.0 client-credentials API clients (private_key_jwt / JWT client assertion, ES256). Region-specific auth surfaces are
  name: Maverics Console Management API
  slug: maverics-console-management-api
artifact_total: 6
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.strata.io/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://strata.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.strata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.strata.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.strata.io/reference/console/api-clients
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.strata.io/guides/getting-started/quick-start
- group: operate
  title: ''
  type: Support
  url: https://www.strata.io/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.strata.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strata-io
- group: operate
  title: ''
  type: StatusPage
  url: https://status.strata.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rubrik.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strata.io/privacy-policy/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.strata.io/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.strata.io/
- group: auth
  title: ''
  type: Security
  url: https://trust.strata.io/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.strata.io/changelog
- group: agent
  href: https://artifacts.apis.io/strata-identity/llms/strata-identity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strata-identity-llms.txt
- group: build
  href: https://artifacts.apis.io/strata-identity/packages/strata-identity-packages.yml
  title: ''
  type: Packages
  url: packages/strata-identity-packages.yml
- group: build
  href: https://artifacts.apis.io/strata-identity/packages/strata-identity-packages.yml
  title: ''
  type: SDKs
  url: packages/strata-identity-packages.yml
- group: auth
  href: https://artifacts.apis.io/strata-identity/authentication/strata-identity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strata-identity-authentication.yml
- group: agent
  href: https://artifacts.apis.io/strata-identity/well-known/strata-identity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strata-identity-well-known.yml
- group: design
  href: https://artifacts.apis.io/strata-identity/conformance/strata-identity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strata-identity-conformance.yml
- group: design
  href: https://artifacts.apis.io/strata-identity/lifecycle/strata-identity-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/strata-identity-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/strata-identity/changelog/strata-identity-changelog.yml
  title: Changelog artifact
  type: ChangeLog
  url: changelog/strata-identity-changelog.yml
- group: auth
  href: https://artifacts.apis.io/strata-identity/security/strata-identity-trust-center.yml
  title: Trust center artifact
  type: TrustCenter
  url: security/strata-identity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/strata-identity/security/strata-identity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strata-identity-domain-security.yml
created: '2026-07-17'
description: Strata Identity is a multi-cloud identity orchestration and agentic AI security company whose Maverics platform lets organizations unify authentication and authorization across multiple clouds, identity providers, and applications, and govern AI agent access at runtime, without rewriting apps or consolidating identity providers. The platform pairs the Maverics Orchestrator, a lightweight identity abstraction layer that routes auth between apps and any IdP (SAML, OIDC, LDAP, Active Directory), with a hosted Maverics Console for visual configuration, policy, and lifecycle management. It adds SSO, MFA, and authorization policy to legacy and modern apps, provides identity continuity during IdP outages, and now secures MCP servers and AI agents through an AI Identity Gateway. The Console exposes a public management API automated with OAuth 2.0 client-credentials clients. Founded by CEO Eric Olden, co-author of the SAML standard and creator of the Identity Query Language (IDQL) and
  the open-source Hexa project; Strata is now part of Rubrik.
image: https://www.strata.io/wp-content/uploads/2025/07/Strata_Preview_Agentic.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at docs.strata.io over HTTP; 3 tools listed.
  name: Strata Identity MCP Server
  slug: strata-identity
- description: Remote MCP server at www.strata.io over HTTP.
  name: Strata Identity MCP Server
  slug: strata-identity-2
modified: '2026-10-06'
name: Strata Identity
nav: Providers
network: true
overview: 'Strata Identity is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Identity, Identity Orchestration, Authentication, and Authorization.


  Strata Identity''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, authentication, and 19 more developer resources.'
random_paper: 14
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 33.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.18
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 36.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strata-identity/strata-identity-2026-09-02T160948.png
security:
- kind: authentication
  name: Strata Identity Authentication
  slug: strata-identity-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Strata Identity Domain Security
  slug: strata-identity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Strata Identity Trust Center
  slug: strata-identity-trust-center
  summary_line: SOC 2, ISO 27001, GDPR, CSA STAR
slug: strata-identity
tags:
- Company
- Identity
- Identity Orchestration
- Authentication
- Authorization
- SSO
- Identity and Access Management
- OAuth
- SAML
- OpenID Connect
- AI Identity
- Security
- Identity Federation
website: https://strata.io
---
