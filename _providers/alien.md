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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: OpenID Connect / OAuth 2.0 identity provider for proof-of-humanity sign-in. Authorization code + PKCE (S256), refresh tokens, optional DPoP (RFC 9449) sender-constrained tokens, and Agent ID (Ed25519)
  name: Alien SSO
  slug: alien-sso
- baseURL: https://sso.alien-api.com
  baseurl_source: declared
  description: Alien API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-07); not the provider's own document.
  name: Alien API
  slug: alien-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/alien/capabilities/alien-capability-edges.yml
  title: Alien Business Capability Map
  type: CapabilityMap
  url: capabilities/alien-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/alien/changelog/alien-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/alien-changelog.yml
- group: design
  href: https://artifacts.apis.io/alien/rules/alien-rules.yml
  title: ''
  type: Spectral
  url: rules/alien-rules.yml
- group: design
  href: https://artifacts.apis.io/alien/json-ld/alien-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/alien-context.jsonld
- group: design
  href: https://artifacts.apis.io/alien/vocabulary/alien-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/alien-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/alien/data-model/alien-data-model.yml
  title: ''
  type: DataModel
  url: data-model/alien-data-model.yml
- group: other
  href: https://artifacts.apis.io/alien/hosts/alien-hosts.yml
  title: ''
  type: Hosts
  url: hosts/alien-hosts.yml
- group: build
  href: https://artifacts.apis.io/alien/integrations/alien-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/alien-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/alien/vendors/alien-vendors.yml
  title: ''
  type: Vendors
  url: vendors/alien-vendors.yml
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
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alien-id/agent-id
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/alien-id/mcon
coverage:
  checked: '2026-12-12'
  detail: Documentation site docs.alien.org is a JavaScript‑rendered Nextra portal, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.alien.org/
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: 'Alien is a proof-of-humanity protocol with its own Layer 1 blockchain that verifies users are real, unique humans without storing biometrics, documents, or personal data — retaining only cryptographic proofs, hashes, and Merkle roots via its Continuous Human Verification Protocol (CHVP). For developers, Alien ships Alien SSO: a standard OpenID Connect / OAuth 2.0 identity provider (authorization code + PKCE, DPoP-bound tokens) that lets apps offer "Sign in with Alien ID" so users prove personhood without sharing name or email. It also provides Alien Agent ID (Ed25519 cryptographic identity linking AI agents to a verified human owner), a Mini Apps SDK, Solana wallet-linking attestations, and first-party JavaScript/React/Python SDKs plus a CLI. Backed by Initialized Capital.'
image: https://alien.org/favicon.ico
json_schemas:
- name: GetOauthAuthorizeResponse
  property_count: 3
  slug: alien-get-oauth-authorize-response
- name: PostApiV1NotificationsSendRequest
  property_count: 4
  slug: alien-post-api-v1-notifications-send-request
- name: PostApiV1NotificationsSendResponse
  property_count: 2
  slug: alien-post-api-v1-notifications-send-response
- name: PostOauthPollResponse
  property_count: 4
  slug: alien-post-oauth-poll-response
- name: PostOauthTokenRequest
  property_count: 5
  slug: alien-post-oauth-token-request
- name: PostOauthTokenResponse
  property_count: 5
  slug: alien-post-oauth-token-response
jsonld:
- class_count: 10
  name: Alien Context
  property_count: 23
  slug: alien-context
layout: provider
modified: '2026-07-17'
name: Alien
nav: Providers
network: true
overview: 'Alien is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Identity, Authentication, and OAuth.


  The Alien catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Alien''s developer surface includes changelog, documentation, API reference, getting-started guide, engineering blog, support, signup flow, and 36 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Alien API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 1
  slug: alien-rules
scopes:
- name: Alien Scopes
  scope_count: 1
  slug: alien-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: developing
  composite: 46.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 44.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.18
  coverage:
    artifact_dirs: 37
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 27.6
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 46.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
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
- name: sign-in-with-alien-id
  slug: alien-sign-in-with-alien-id
  url: https://artifacts.apis.io/alien/skills/alien-sign-in-with-alien-id.md
- name: verify-an-alien-agent-id
  slug: alien-verify-agent-id
  url: https://artifacts.apis.io/alien/skills/alien-verify-agent-id.md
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
