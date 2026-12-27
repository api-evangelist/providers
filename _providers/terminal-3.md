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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 25.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Terminal 3 Agentic Access
  operation_count: 24
  slug: terminal-3-agentic-access
  summary_line: 24 operations · 13 acting
api_count: 1
apis:
- baseURL: https://staging.terminal3.io
  baseurl_source: declared
  description: Decentralized identifier (DID) operations.
  name: Terminal 3 DID V1 API
  slug: terminal-3-did-v1-api
- baseURL: https://staging.terminal3.io
  baseurl_source: declared
  description: OpenID Connect authorization, token, userinfo, and credential operations (v1).
  name: Terminal 3 OpenID Connect V1 API
  slug: terminal-3-openid-connect-v1-api
- baseURL: https://staging.terminal3.io
  baseurl_source: declared
  description: OpenID Connect token and userinfo operations (v2).
  name: Terminal 3 OpenID Connect V2 API
  slug: terminal-3-openid-connect-v2-api
- baseURL: https://staging.terminal3.io
  baseurl_source: declared
  description: Manage sub-clients under a Terminal 3 tenant.
  name: Terminal 3 Sub Client V1 API
  slug: terminal-3-sub-client-v1-api
- baseURL: https://staging.terminal3.io
  baseurl_source: declared
  description: Create, update, and send transactional email templates.
  name: Terminal 3 Transactional Email Template V1 API
  slug: terminal-3-transactional-email-template-v1-api
- baseURL: https://staging.terminal3.io
  baseurl_source: declared
  description: User creation and user data (social data, wallet addresses).
  name: Terminal 3 User V1 API
  slug: terminal-3-user-v1-api
- baseURL: https://staging.terminal3.io
  baseurl_source: declared
  description: Verifiable Credential issuer operations.
  name: Terminal 3 VC V1 API
  slug: terminal-3-vc-v1-api
artifact_total: 24
collections:
- collection_type: open
  name: Terminal 3 DID V1 API
  slug: open-terminal-3-did-v1-api
- collection_type: open
  name: Terminal 3 DID V1 OpenID Connect V1 API
  slug: open-terminal-3-openid-connect-v1-api
- collection_type: open
  name: Terminal 3 DID V1 OpenID Connect V2 API
  slug: open-terminal-3-openid-connect-v2-api
- collection_type: open
  name: Terminal 3 DID V1 Sub Client V1 API
  slug: open-terminal-3-sub-client-v1-api
- collection_type: open
  name: Terminal 3 DID V1 Transactional Email Template V1 API
  slug: open-terminal-3-transactional-email-template-v1-api
- collection_type: open
  name: Terminal 3 DID V1 User V1 API
  slug: open-terminal-3-user-v1-api
- collection_type: open
  name: Terminal 3 DID V1 VC V1 API
  slug: open-terminal-3-vc-v1-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.terminal3.io/rss/
- group: other
  href: https://artifacts.apis.io/terminal-3/overlays/terminal-3-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/terminal-3-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/terminal-3/agentic-access/terminal-3-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/terminal-3-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/terminal-3/security/terminal-3-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/terminal-3-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/terminal-3/security/terminal-3-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/terminal-3-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://terminal3.io/security
- group: auth
  title: ''
  type: Compliance
  url: https://terminal3.io/security
- group: auth
  href: https://artifacts.apis.io/terminal-3/security/terminal-3-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terminal-3-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/terminal-3/authentication/terminal-3-authentication.yml
  title: ''
  type: Authentication
  url: authentication/terminal-3-authentication.yml
- group: build
  href: https://artifacts.apis.io/terminal-3/packages/terminal-3-packages.yml
  title: ''
  type: Packages
  url: packages/terminal-3-packages.yml
- group: build
  href: https://artifacts.apis.io/terminal-3/packages/terminal-3-packages.yml
  title: ''
  type: SDKs
  url: packages/terminal-3-packages.yml
- group: agent
  href: https://artifacts.apis.io/terminal-3/mcp/terminal-3-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/terminal-3-mcp.yml
- group: agent
  href: https://artifacts.apis.io/terminal-3/llms/terminal-3-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/terminal-3-llms.txt
- group: design
  href: https://artifacts.apis.io/terminal-3/conformance/terminal-3-conformance.yml
  title: ''
  type: Conformance
  url: conformance/terminal-3-conformance.yml
- group: design
  href: https://artifacts.apis.io/terminal-3/errors/terminal-3-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/terminal-3-problem-types.yml
- group: design
  href: https://artifacts.apis.io/terminal-3/lifecycle/terminal-3-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/terminal-3-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.terminal3.io
- group: design
  href: https://artifacts.apis.io/terminal-3/conventions/terminal-3-conventions.yml
  title: ''
  type: Conventions
  url: conventions/terminal-3-conventions.yml
- group: operate
  href: https://artifacts.apis.io/terminal-3/changelog/terminal-3-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/terminal-3-changelog.yml
- group: start
  href: https://artifacts.apis.io/terminal-3/sandbox/terminal-3-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/terminal-3-sandbox.yml
- group: design
  href: https://artifacts.apis.io/terminal-3/data-model/terminal-3-data-model.yml
  title: ''
  type: DataModel
  url: data-model/terminal-3-data-model.yml
- group: agent
  href: https://artifacts.apis.io/terminal-3/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.terminal3.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.terminal3.io
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.terminal3.io/developers/adk/get-started/quickstart
- group: operate
  title: ''
  type: Support
  url: https://t.me/terminal3developer
- group: company
  title: ''
  type: Blog
  url: https://blog.terminal3.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Terminal-3
- group: start
  title: ''
  type: SignUp
  url: https://docs.terminal3.io/developers/adk/get-started/prerequisites/request-test-tokens
- group: commercial
  title: ''
  type: TermsOfService
  url: https://terminal3.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://terminal3.io/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://terminal3.io
- group: commercial
  href: https://artifacts.apis.io/terminal-3/terms/terminal-3-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terminal-3-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terminal-3/privacy/terminal-3-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terminal-3-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terminal-3/compliance/terminal-3-compliance.yml
  title: ''
  type: Attestations
  url: compliance/terminal-3-compliance.yml
- group: other
  href: https://artifacts.apis.io/terminal-3/eligibility/terminal-3-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terminal-3-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/terminal-3/ai-preferences/terminal-3-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/terminal-3-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/terminal-3/data-license/terminal-3-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terminal-3-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/terminal-3/private-doc-scanner
created: '2026-07-17'
description: Terminal 3 (T3) is a data-freedom and decentralized-identity company (founded 2023, Hong Kong) building privacy-preserving identity, verifiable credentials, and confidential computing infrastructure. Its products include T3 Verify (enterprise KYC/AML with real-time identity and liveness verification across 190+ countries and reusable verifiable credentials), T3 Identity (full-stack digital identity with passwordless auth, OpenID Connect SSO, decentralized identifiers, and verifiable credentials), Agent Command (secure, cryptographically verifiable AI-agent identity, permissions, and audit), and the T3 Network (T3N) — a hardware-secured confidential-computing network running tenant TEE contracts inside Intel TDX enclaves. Terminal 3 publishes a REST API (DID, OpenID Connect, verifiable credentials, sub-clients, transactional email, and user data) and an Agent Developer Kit (ADK) with a first-party TypeScript SDK family. Backed by 500 Global, ConsenSys Mesh, CMCC Global, Bixin
  Ventures, and Cherubic Ventures.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terminal-3.png
layout: provider
modified: '2026-10-06'
name: Terminal 3
nav: Providers
network: true
overview: 'Terminal 3 publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including DID V1 API, OpenID Connect V1 API, OpenID Connect V2 API, and 4 more. Tagged areas include Company, Identity, Decentralized Identity, Verifiable Credentials, and OpenID Connect.


  The Terminal 3 catalog on APIs.io includes 1 Spectral governance ruleset.


  Terminal 3''s developer surface includes authentication, changelog, sandbox, documentation, getting-started guide, support, engineering blog, and 32 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Terminal 3 API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: terminal-3-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.24
      facet: regulatory
      mean: 15.1
      score: 36.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.67
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 14.5
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 47.6
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 7
      marker_coverage: 100.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 36.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/terminal-3/terminal-3-2026-09-02T163133.png
security:
- kind: authentication
  name: Terminal 3 Authentication
  slug: terminal-3-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Terminal 3 Domain Security
  slug: terminal-3-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Terminal 3 Vulnerability Disclosure
  slug: terminal-3-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Terminal 3 Trust Center
  slug: terminal-3-trust-center
  summary_line: SOC 2, SOC 2 Type 1, ISO 27001
skill_count: 4
skills:
- name: Issue and store a verifiable credential
  slug: terminal-3-issue-verifiable-credential
  url: https://artifacts.apis.io/terminal-3/skills/terminal-3-issue-verifiable-credential.md
- name: Onboard a user and read their identity data
  slug: terminal-3-onboard-user-and-read-identity
  url: https://artifacts.apis.io/terminal-3/skills/terminal-3-onboard-user-and-read-identity.md
- name: Authenticate a user with OpenID Connect
  slug: terminal-3-openid-connect-login
  url: https://artifacts.apis.io/terminal-3/skills/terminal-3-openid-connect-login.md
- name: t3n-adk-quickstart
  slug: terminal-3-t3n-adk-quickstart
  url: https://artifacts.apis.io/terminal-3/skills/terminal-3-t3n-adk-quickstart.md
slug: terminal-3
tags:
- Company
- Identity
- Decentralized Identity
- Verifiable Credentials
- OpenID Connect
- KYC
- AML
- Confidential Computing
- AI Agents
- Privacy
- Web3
- DID
website: https://terminal3.io
---
