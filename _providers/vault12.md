---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Open-source NaCl-based cryptographic relay operated as asynchronous "dead drops" for end-to-end-encrypted device-to-device communication. Clients establish anonymous session keys via a proof-of-work h
  name: Vault12 Zax Cryptographic Relay API
  slug: vault12-zax-cryptographic-relay-api
artifact_total: 4
common:
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/vault12/zax/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/vault12/zax/releases
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/vault12/zax/blob/main/CONTRIBUTING.md
- group: commercial
  title: MIT
  type: License
  url: https://github.com/vault12/zax/blob/main/LICENSE
- group: auth
  href: https://artifacts.apis.io/vault12/security/vault12-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vault12-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vault12.com
- group: company
  title: ''
  type: Blog
  url: https://vault12.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://vault12.com/help/
- group: commercial
  title: ''
  type: Pricing
  url: https://vault12.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vault12.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vault12.com/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vault12.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/vault12
- group: build
  href: https://artifacts.apis.io/vault12/packages/vault12-packages.yml
  title: ''
  type: Packages
  url: packages/vault12-packages.yml
- group: build
  href: https://artifacts.apis.io/vault12/packages/vault12-packages.yml
  title: ''
  type: SDKs
  url: packages/vault12-packages.yml
- group: agent
  href: https://artifacts.apis.io/vault12/well-known/vault12-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vault12-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vault12/scopes/vault12-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vault12-scopes.yml
- group: auth
  href: https://artifacts.apis.io/vault12/authentication/vault12-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vault12-authentication.yml
- group: design
  href: https://artifacts.apis.io/vault12/conformance/vault12-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vault12-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vault12/llms/vault12-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vault12-llms.txt
- group: start
  href: https://artifacts.apis.io/vault12/sandbox/vault12-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vault12-sandbox.yml
- group: design
  href: https://artifacts.apis.io/vault12/lifecycle/vault12-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vault12-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vault12/changelog/vault12-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vault12-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/vault12/terms/vault12-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vault12-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vault12/privacy/vault12-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vault12-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vault12/eligibility/vault12-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vault12-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vault12/ai-preferences/vault12-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vault12-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vault12/data-license/vault12-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vault12-data-license.yml
created: '2026-07-17'
description: Vault12 is a non-custodial crypto asset security company whose Vault12 Guard mobile app backs up wallet seed phrases and private keys using Shamir's Secret Sharing across a decentralized network of appointed Guardians, with designated legacy contacts for crypto inheritance — no cloud storage and no custody of funds. Its developer surface is open source, centered on the Zax NaCl-based cryptographic relay (asynchronous end-to-end-encrypted device-to-device messaging and file exchange), the glow.ts client library, and native Shamir's Secret Sharing implementations, plus RFC 8414 OAuth 2.0 authorization-server metadata published on vault12.com and a public Zax test relay at zt.vault12.com.
image: https://assets.rbl.ms/27528763/origin.png
layout: provider
modified: '2026-07-21'
name: Vault12
nav: Providers
network: true
overview: 'Vault12 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Security, Backup, and Inheritance.


  Vault12''s developer surface includes engineering blog, support, pricing, authentication, sandbox, changelog, and 22 more developer resources.'
random_paper: 15
scopes:
- name: Vault12 Scopes
  scope_count: 4
  slug: vault12-scopes
  summary_line: 4 scopes · authorizationCode/implicit/password/refresh_token
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 19.5
      score: 29.7
      weight: 0.15
    - against: base
      contribution: 1.86
      facet: open_source
      score: 50.0
      weight: 0.1
    base: 31.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 31.0
  open_source:
    applies: true
    score: 50.0
  previous_composite: 34.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vault12/vault12-2026-09-02T165503.png
security:
- kind: authentication
  name: Vault12 Authentication
  slug: vault12-authentication
  summary_line: oauth2/session-handshake · 2 schemes
- kind: domain-security
  name: Vault12 Domain Security
  slug: vault12-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: vault12
tags:
- Company
- Cryptocurrency
- Security
- Backup
- Inheritance
- Wallets
- Cryptography
- Secret Sharing
- Key Management
website: https://vault12.com
---
