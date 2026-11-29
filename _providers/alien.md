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
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: OpenID Connect / OAuth 2.0 identity provider for proof-of-humanity sign-in. Authorization code + PKCE (S256), refresh tokens, optional DPoP (RFC 9449) sender-constrained tokens, and Agent ID (Ed25519)
  name: Alien SSO
  slug: alien-sso
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/alien/security/alien-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/alien-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://alien.org/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.alien.org
- group: docs
  title: ''
  type: Documentation
  url: https://docs.alien.org
- group: docs
  title: ''
  type: APIReference
  url: https://docs.alien.org/sso-api-reference/api-reference-core
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.alien.org/sso-guide/introduction
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/alien-id
- group: company
  title: ''
  type: Blog
  url: https://alien.org/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/alien
- group: start
  title: ''
  type: SignUp
  url: https://app.alien.org
- group: commercial
  title: ''
  type: TermsOfService
  url: https://alien.org/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://alien.org/legal/privacy
- group: company
  title: ''
  type: Twitter
  url: https://x.com/alienorg
- group: build
  href: https://artifacts.apis.io/alien/packages/alien-packages.yml
  title: ''
  type: Packages
  url: packages/alien-packages.yml
- group: build
  href: https://artifacts.apis.io/alien/packages/alien-packages.yml
  title: ''
  type: SDKs
  url: packages/alien-packages.yml
- group: build
  href: https://artifacts.apis.io/alien/cli/alien-cli.yml
  title: ''
  type: CLI
  url: cli/alien-cli.yml
- group: design
  href: https://artifacts.apis.io/alien/components/alien-components.yml
  title: ''
  type: Components
  url: components/alien-components.yml
- group: agent
  href: https://artifacts.apis.io/alien/well-known/alien-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/alien-well-known.yml
- group: agent
  href: https://artifacts.apis.io/alien/llms/alien-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/alien-llms.txt
- group: auth
  href: https://artifacts.apis.io/alien/authentication/alien-authentication.yml
  title: ''
  type: Authentication
  url: authentication/alien-authentication.yml
- group: auth
  href: https://artifacts.apis.io/alien/scopes/alien-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/alien-scopes.yml
- group: design
  href: https://artifacts.apis.io/alien/conventions/alien-conventions.yml
  title: ''
  type: Conventions
  url: conventions/alien-conventions.yml
- group: design
  href: https://artifacts.apis.io/alien/conformance/alien-conformance.yml
  title: ''
  type: Conformance
  url: conformance/alien-conformance.yml
- group: design
  href: https://artifacts.apis.io/alien/errors/alien-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/alien-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/alien/mcp/alien-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/alien-mcp.yml
- group: design
  href: https://artifacts.apis.io/alien/lifecycle/alien-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/alien-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/alien/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/alien/terms/alien-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/alien-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/alien/privacy/alien-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/alien-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/alien/eligibility/alien-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/alien-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/alien/ai-preferences/alien-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/alien-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/alien/data-license/alien-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/alien-data-license.yml
created: '2026-07-17'
description: 'Alien is a proof-of-humanity protocol with its own Layer 1 blockchain that verifies users are real, unique humans without storing biometrics, documents, or personal data — retaining only cryptographic proofs, hashes, and Merkle roots via its Continuous Human Verification Protocol (CHVP). For developers, Alien ships Alien SSO: a standard OpenID Connect / OAuth 2.0 identity provider (authorization code + PKCE, DPoP-bound tokens) that lets apps offer "Sign in with Alien ID" so users prove personhood without sharing name or email. It also provides Alien Agent ID (Ed25519 cryptographic identity linking AI agents to a verified human owner), a Mini Apps SDK, Solana wallet-linking attestations, and first-party JavaScript/React/Python SDKs plus a CLI. Backed by Initialized Capital.'
image: https://alien.org/favicon.ico
layout: provider
modified: '2026-07-17'
name: Alien
nav: Providers
network: true
overview: 'Alien is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Identity, Authentication, and OAuth.


  Alien''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, signup flow, CLI, and 25 more developer resources.'
random_paper: 1
scopes:
- name: Alien Scopes
  scope_count: 1
  slug: alien-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    base: 33.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.28
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 73.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 35.3
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/alien/alien-2026-07-25T195612.png
security:
- kind: authentication
  name: Alien Authentication
  slug: alien-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Alien Domain Security
  slug: alien-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Sign in with Alien ID
  slug: alien-sign-in-with-alien-id
- name: Verify an Alien Agent ID
  slug: alien-verify-agent-id
slug: alien
tags:
- Company
- Cryptocurrency
- Identity
- Authentication
- OAuth
- OpenID Connect
- Proof of Humanity
- Blockchain
- Solana
- Agents
website: https://alien.org/
---
