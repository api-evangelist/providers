---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 2
  name: CodeB Agentic Access
  operation_count: 86
  slug: codeb-agentic-access
  summary_line: 86 operations · 32 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Read-only bridge health passthroughs
  name: CodeB Bridge Health API
  slug: codeb-bridge-health-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Chat platform — DM, groups, file transfers, invitations
  name: CodeB Chat API
  slug: codeb-chat-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Email-to-chat channel (SMTP-in / IMAP)
  name: CodeB Chat Email API
  slug: codeb-chat-email-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Anonymous 'Chat with us' visitor widget
  name: CodeB Chat Widget API
  slug: codeb-chat-widget-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Remote signing for EU Digital Identity Wallets (Cloud Signature Consortium API v2.0.0.2 profile + its OAuth 2.0 authorization server). Advanced electronic signatures (AdES) with a per-user signing cer
  name: CodeB Csc Rqes API
  slug: codeb-csc-rqes-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: OpenID4VCI issuer — offer / token / credential / jwks / metadata
  name: CodeB Eu Wallet Issuer API
  slug: codeb-eu-wallet-issuer-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: OpenID4VP 1.0 + HAIP 1.0 verifier — vp-start / vp-request / vp-response
  name: CodeB Eu Wallet Verifier API
  slug: codeb-eu-wallet-verifier-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: EU List of Trusted Lists cache + anchor resolution
  name: CodeB Lotl API
  slug: codeb-lotl-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: EUDI §5f Network-Access-via-PID — scope=network_access, signed WiFi/APN configs
  name: CodeB Network Access API
  slug: codeb-network-access-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: OpenID Federation 1.0 — entity statement, trust chain
  name: CodeB Oidc Federation API
  slug: codeb-oidc-federation-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: OpenID Connect Provider — authorize/token/userinfo/discovery/JWKS
  name: CodeB Oidc Op API
  slug: codeb-oidc-op-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Property-Management inbox integration
  name: CodeB Pms API
  slug: codeb-pms-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: RP verifier certificate CA (WRPAC-lite)
  name: CodeB Rp Cert API
  slug: codeb-rp-cert-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: The signaling API from CodeB — 5 operation(s) for signaling.
  name: CodeB Signaling API
  slug: codeb-signaling-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Tenant admin — trunks, users, routes, ACL, whitelist
  name: CodeB Sip Admin API
  slug: codeb-sip-admin-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: v1 REST — outbound AI, numbers, transcripts, routes, webhooks
  name: CodeB V1 Rest API
  slug: codeb-v1-rest-api
- baseURL: https://phone.aloaha.com
  baseurl_source: declared
  description: Standardised /.well-known/* aliases
  name: CodeB Well Known API
  slug: codeb-well-known-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/codeb/capabilities/codeb-capability-edges.yml
  title: CodeB Business Capability Map
  type: CapabilityMap
  url: capabilities/codeb-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/codeb/agentic-access/codeb-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/codeb-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/codeb/plans/codeb-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codeb-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codeb/rules/codeb-rules.yml
  title: ''
  type: Spectral
  url: rules/codeb-rules.yml
- group: design
  href: https://artifacts.apis.io/codeb/json-ld/codeb-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codeb-context.jsonld
- group: design
  href: https://artifacts.apis.io/codeb/vocabulary/codeb-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codeb-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codeb/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codeb/data-model/codeb-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codeb-data-model.yml
- group: build
  href: https://artifacts.apis.io/codeb/cli/codeb-cli.yml
  title: ''
  type: CLI
  url: cli/codeb-cli.yml
- group: operate
  href: https://artifacts.apis.io/codeb/changelog/codeb-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/codeb-changelog.yml
- group: design
  href: https://artifacts.apis.io/codeb/errors/codeb-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codeb-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codeb/conformance/codeb-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codeb-conformance.yml
- group: auth
  href: https://artifacts.apis.io/codeb/well-known/codeb-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeb-www-security.txt
- group: auth
  href: https://artifacts.apis.io/codeb/well-known/codeb-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/codeb-security.txt
- group: agent
  href: https://artifacts.apis.io/codeb/well-known/codeb-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codeb-well-known.yml
- group: other
  href: https://artifacts.apis.io/codeb/hosts/codeb-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codeb-hosts.yml
- group: auth
  href: https://artifacts.apis.io/codeb/security/codeb-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeb-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/codeb/authentication/codeb-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codeb-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.codeb.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.codeb.io/manual/index.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.codeb.io/manual/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.codeb.io/manual/installation.html
- group: operate
  title: ''
  type: Support
  url: https://www.codeb.io/support.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.codeb.io/pricing.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codeb.io/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.codeb.io/refund.html
created: '2026-11-29'
description: CodeB provides sovereign identity and self‑hosted WebRTC solutions, offering on‑premises multi‑factor authentication, password‑less credential providers, and secure Windows logon without any cloud dependency. Their products include NFC card, TOTP, PKI smartcard, and USB token integrations, supporting Active Directory, Entra ID, and local accounts across Windows 8 to Server 2025. CodeB emphasizes air‑gap deployment, privacy, and enterprise‑grade security.
json_schemas:
- name: CscRqesCredentialInfo
  property_count: 9
  slug: codeb-csc-rqes-credential-info
- name: CscRqesInfo
  property_count: 16
  slug: codeb-csc-rqes-info
- name: CscRqesTokenResponse
  property_count: 5
  slug: codeb-csc-rqes-token-response
- name: NetworkConfig
  property_count: 9
  slug: codeb-network-config
- name: OidcDiscovery
  property_count: 13
  slug: codeb-oidc-discovery
- name: VpResponseResult
  property_count: 5
  slug: codeb-vp-response-result
jsonld:
- class_count: 12
  name: Codeb Context
  property_count: 67
  slug: codeb-context
layout: provider
modified: '2026-11-29'
name: CodeB
nav: Providers
network: true
overview: 'CodeB publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Bridge Health API, Chat API, Chat Email API, and 14 more. Tagged areas include Company, Identity, Security, WebRTC, and On-Premises.


  The CodeB catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CodeB''s developer surface includes CLI, changelog, authentication, documentation, API reference, getting-started guide, support, and 19 more developer resources.'
plans:
- name: CodeB Plans Pricing
  plan_count: 2
  slug: codeb-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: CodeB API Rules
  rule_count: 61
  severity_counts:
    error: 51
    hint: 0
    info: 5
    warn: 5
  slug: codeb-rules
score:
  band: developing
  composite: 52.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 49.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.22
  coverage:
    artifact_dirs: 25
    catalog_earned: 68.8
    catalog_earned_first_party: 8.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 59.4
    developer_ergonomics: 64.5
    discoverability: 73.2
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: CodeB Authentication
  slug: codeb-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: CodeB Domain Security
  slug: codeb-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: codeb-eu-wallet-verifier
  slug: codeb-eu-wallet-verifier
  url: https://artifacts.apis.io/codeb/skills/codeb-eu-wallet-verifier.md
- name: codeb-issue-credential
  slug: codeb-issue-credential
  url: https://artifacts.apis.io/codeb/skills/codeb-issue-credential.md
- name: codeb-place-and-hangup-call
  slug: codeb-place-and-hangup-call
  url: https://artifacts.apis.io/codeb/skills/codeb-place-and-hangup-call.md
- name: codeb-reply-to-thread
  slug: codeb-reply-to-thread
  url: https://artifacts.apis.io/codeb/skills/codeb-reply-to-thread.md
- name: codeb-sign-document-hash
  slug: codeb-sign-document-hash
  url: https://artifacts.apis.io/codeb/skills/codeb-sign-document-hash.md
slug: codeb
tags:
- Company
- Identity
- Security
- WebRTC
- On-Premises
- MFA
website: https://www.codeb.io
---
