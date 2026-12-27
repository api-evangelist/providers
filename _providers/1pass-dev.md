---
access_model:
  confidence: high
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: 1pass Agentic Access
  operation_count: 39
  slug: 1pass-dev-agentic-access
  summary_line: 39 operations · 23 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: 'Server-to-server API that AI agents (or their SDK / MCP) call to request a human approval before taking an action: create an approval request (CIBA auth_req_id), poll its status, and cancel it. Reques'
  name: logi Agent Approval Gate API
  slug: agent-approval-gate-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: OAuth 앱 CRUD + 관리 API (PAK 인증)
  name: 1pass Developer API
  slug: 1pass-dev-developer-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: v0.4 anonymous-first 부트스트랩 + DeviceCredential lifecycle
  name: 1pass Devices API
  slug: 1pass-dev-devices-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: Authorization Code + PKCE + Refresh Rotation
  name: 1pass OAuth 2.0 API
  slug: 1pass-dev-oauth-2-0-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: The OAuth 2.0 / QR Login API from 1pass, for oauth 2.0 / qr login.
  name: 1pass OAuth 2.0 / QR Login API
  slug: 1pass-dev-oauth-2-0-qr-login-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: OpenID Connect 1.0 확장 (id_token, userinfo, jwks)
  name: 1pass OIDC API
  slug: 1pass-dev-oidc-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: WebAuthn / FIDO2 passwordless 인증
  name: 1pass Passkey API
  slug: 1pass-dev-passkey-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: PAK 인증 기반 사용자 API (CLI/MCP용)
  name: 1pass Personal API
  slug: 1pass-dev-personal-api-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: Wallet-style push approval (모바일 앱이 OAuth 승인을 푸시 알림으로 처리)
  name: 1pass Push API
  slug: 1pass-dev-push-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: The QR Login (Internal — Mobile App) API from 1pass, for qr login (internal — mobile app).
  name: 1pass QR Login (Internal — Mobile App) API
  slug: 1pass-dev-qr-login-internal-mobile-app-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: 웹/앱 세션 (쿠키 기반)
  name: 1pass Session API
  slug: 1pass-dev-session-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: 네이티브 앱용 Sign in with Apple / Google (id_token 검증 + 익명-우선 user resolution)
  name: 1pass SSO API
  slug: 1pass-dev-sso-api
- baseURL: https://api.1pass.dev
  baseurl_source: declared
  description: RP-initiated 사용자 신원 재확인 — 로그인과 무관한 시점의 승인/거절 + 서명 영수증
  name: 1pass Verification API
  slug: 1pass-dev-verification-api
artifact_total: 31
common:
- group: agent
  href: https://artifacts.apis.io/1pass-dev/agentic-access/1pass-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/1pass-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/1pass-dev/rate-limits/1pass-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/1pass-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/1pass-dev/plans/1pass-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/1pass-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/1pass-dev/rules/1pass-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/1pass-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/1pass-dev/json-ld/1pass-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/1pass-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/1pass-dev/vocabulary/1pass-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/1pass-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/1pass-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/1pass-dev/data-model/1pass-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/1pass-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/1pass-dev/cli/1pass-dev-cli.yml
  title: ''
  type: CLI
  url: cli/1pass-dev-cli.yml
- group: operate
  href: https://artifacts.apis.io/1pass-dev/changelog/1pass-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/1pass-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/1pass-dev/conventions/1pass-dev-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/1pass-dev-conventions.yml
- group: design
  href: https://artifacts.apis.io/1pass-dev/conventions/1pass-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/1pass-dev-conventions.yml
- group: start
  href: https://artifacts.apis.io/1pass-dev/sandbox/1pass-dev-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/1pass-dev-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/1pass-dev/scopes/1pass-dev-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/1pass-dev-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.1pass.dev/guide/webhooks
- group: design
  href: https://artifacts.apis.io/1pass-dev/lifecycle/1pass-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/1pass-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/1pass-dev/errors/1pass-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/1pass-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/1pass-dev/conformance/1pass-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/1pass-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/1pass-dev/llms/1pass-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1pass-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/1pass-dev/llms/1pass-dev-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/1pass-dev-api-llms.txt
- group: build
  href: https://artifacts.apis.io/1pass-dev/mcp/1pass-dev-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/1pass-dev-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/1pass-dev/mcp/1pass-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/1pass-dev-mcp.yml
- group: auth
  href: https://artifacts.apis.io/1pass-dev/well-known/1pass-dev-dcode-labs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/1pass-dev-dcode-labs-security.txt
- group: agent
  href: https://artifacts.apis.io/1pass-dev/well-known/1pass-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/1pass-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/1pass-dev/hosts/1pass-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/1pass-dev-hosts.yml
- group: build
  href: https://artifacts.apis.io/1pass-dev/integrations/1pass-dev-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/1pass-dev-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/1pass-dev/packages/1pass-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/1pass-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/1pass-dev/packages/1pass-dev-packages.yml
  title: ''
  type: Packages
  url: packages/1pass-dev-packages.yml
- group: auth
  href: https://artifacts.apis.io/1pass-dev/authentication/1pass-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/1pass-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/1pass-dev/security/1pass-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/1pass-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://1pass.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.1pass.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.1pass.dev/reference/api
- group: docs
  title: ''
  type: APIReference
  url: https://docs.1pass.dev/reference/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.1pass.dev/guide/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://start.1pass.dev/developer
- group: start
  title: ''
  type: Login
  url: https://start.1pass.dev/console/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dcode-co
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.1pass.dev/reference/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dcode-labs.com/logi/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dcode-labs.com/logi/terms/
- group: operate
  title: ''
  type: Support
  url: https://docs.1pass.dev/guide/troubleshooting
- group: operate
  title: ''
  type: FAQ
  url: https://docs.1pass.dev/guide/faq
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://dcode-labs.com/logi/privacy/
- group: other
  title: ''
  type: Subprocessors
  url: https://dcode-labs.com/logi/privacy/
- group: operate
  title: ''
  type: IncidentNotification
  url: https://dcode-labs.com/logi/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://dcode-labs.com/logi/privacy/
created: '2026-12-24'
description: 1pass (logi by 1Pass, operated by the Korean company Dcode) is an app-based identity provider that lets developers add Google, Kakao and Apple social login, passkeys and two-step verification to their apps through standard OAuth 2.0 and OpenID Connect. Users approve logins from the 1pass mobile app via QR or push approval, and relying parties can request step-up identity re-verification for payments and other high-risk actions. Developers integrate with first-party SDKs for browser, Node.js, Python, Ruby, Flutter, React Native, Swift and Android, a Homebrew/RubyGems CLI, and a local MCP server; an Agent Approval Gate API lets AI agents request human approval before acting.
image: https://1pass.dev/og.png
json_schemas:
- name: Application
  property_count: 9
  slug: 1pass-dev-application
- name: DeviceBootstrapResponse
  property_count: 6
  slug: 1pass-dev-device-bootstrap-response
- name: NativeSsoSessionResponse
  property_count: 7
  slug: 1pass-dev-native-sso-session-response
- name: TokenResponse
  property_count: 6
  slug: 1pass-dev-token-response
- name: VerificationCreateResponse
  property_count: 8
  slug: 1pass-dev-verification-create-response
- name: VerificationReceipt
  property_count: 0
  slug: 1pass-dev-verification-receipt
jsonld:
- class_count: 14
  name: 1Pass Dev Context
  property_count: 46
  slug: 1pass-dev-context
layout: provider
mcp_servers:
- description: Official MCP server for logi (by 1Pass), distributed on npm as @1pass/mcp. The provider documents it as a DEV-TIME onboarding tool (inspect OAuth apps, add/remove redirect URIs, read login history and
  name: logi MCP server (@1pass/mcp)
  slug: logi-mcp-server-1pass-mcp
modified: '2026-12-24'
name: 1pass
nav: Providers
network: true
overview: '1pass publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Developer API, Devices API, OAuth 2.0 API, and 10 more. Tagged areas include Company, Identity, Authentication, OAuth, and OpenID Connect.


  The 1pass catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  1pass'' developer surface includes CLI, changelog, sandbox, authentication, documentation, API reference, getting-started guide, and 40 more developer resources.'
plans:
- name: 1pass Plans Pricing
  plan_count: 1
  slug: 1pass-dev-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 12
  name: 1pass Rate Limits
  slug: 1pass-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: 1pass API Rules
  rule_count: 63
  severity_counts:
    error: 54
    hint: 0
    info: 3
    warn: 6
  slug: 1pass-dev-rules
scopes:
- name: 1pass Scopes
  scope_count: 13
  slug: 1pass-dev-scopes
  summary_line: 13 scopes
score:
  band: exemplar
  composite: 66.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.15
      facet: regulatory
      mean: 15.1
      score: 49.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.57
  coverage:
    artifact_dirs: 29
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 73.3
    developer_ergonomics: 78.5
    discoverability: 81.7
    operational_transparency: 64.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 12
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: 1pass Authentication
  slug: 1pass-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: 1pass Domain Security
  slug: 1pass-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: 1pass-dev-manage-oauth-apps
  slug: 1pass-dev-manage-oauth-apps
  url: https://artifacts.apis.io/1pass-dev/skills/1pass-dev-manage-oauth-apps.md
- name: 1pass-dev-oauth-pkce-login
  slug: 1pass-dev-oauth-pkce-login
  url: https://artifacts.apis.io/1pass-dev/skills/1pass-dev-oauth-pkce-login.md
- name: 1pass-dev-step-up-verification
  slug: 1pass-dev-step-up-verification
  url: https://artifacts.apis.io/1pass-dev/skills/1pass-dev-step-up-verification.md
slug: 1pass-dev
tags:
- Company
- Identity
- Authentication
- OAuth
- OpenID Connect
- Passkeys
- Social Login
- SSO
- MCP
- South Korea
website: https://1pass.dev/
---
