---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Turnkey Agentic Access
  operation_count: 21
  slug: turnkey-agentic-access
  summary_line: 21 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.turnkey.com/public/v1
  baseurl_source: declared
  description: Root organization and sub-organization management.
  name: Turnkey Organizations API
  slug: turnkey-organizations-api
- baseURL: https://api.turnkey.com/public/v1
  baseurl_source: declared
  description: Standalone raw private keys.
  name: Turnkey Private Keys API
  slug: turnkey-private-keys-api
- baseURL: https://api.turnkey.com/public/v1
  baseurl_source: declared
  description: Transaction and raw payload signing activities.
  name: Turnkey Signing API
  slug: turnkey-signing-api
- baseURL: https://api.turnkey.com/public/v1
  baseurl_source: declared
  description: Users, authenticators, API keys, and the policy engine.
  name: Turnkey Users & Policies API
  slug: turnkey-users-policies-api
- baseURL: https://api.turnkey.com/public/v1
  baseurl_source: declared
  description: HD wallets and wallet accounts.
  name: Turnkey Wallets API
  slug: turnkey-wallets-api
artifact_total: 19
collections:
- collection_type: open
  name: Turnkey Organizations API
  slug: open-turnkey-organizations-api
- collection_type: open
  name: Turnkey Organizations Private Keys API
  slug: open-turnkey-private-keys-api
- collection_type: open
  name: Turnkey Organizations Signing API
  slug: open-turnkey-signing-api
- collection_type: open
  name: Turnkey Organizations Users & Policies API
  slug: open-turnkey-users-policies-api
- collection_type: open
  name: Turnkey Organizations Wallets API
  slug: open-turnkey-wallets-api
- collection_type: open
  name: Turnkey API
  slug: open-turnkey
common:
- group: other
  href: https://artifacts.apis.io/turnkey/capabilities/turnkey-capability-edges.yml
  title: Turnkey Business Capability Map
  type: CapabilityMap
  url: capabilities/turnkey-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/turnkey/agentic-access/turnkey-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/turnkey-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/turnkey/security/turnkey-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/turnkey-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/turnkey/security/turnkey-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/turnkey-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/turnkey/authentication/turnkey-authentication.yml
  title: ''
  type: Authentication
  url: authentication/turnkey-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tkhq
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/turnkeyhq
- group: company
  title: ''
  type: Website
  url: https://www.turnkey.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.turnkey.com
- group: commercial
  href: https://artifacts.apis.io/turnkey/plans/turnkey-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/turnkey-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/turnkey/rate-limits/turnkey-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/turnkey-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/turnkey/finops/turnkey-finops.yml
  title: ''
  type: FinOps
  url: finops/turnkey-finops.yml
created: '2026-06-20'
description: Turnkey is secure wallet infrastructure and a key-management / signing platform for crypto. Its API-first platform runs private key generation and signing inside verifiable secure enclaves (TEEs), exposing an RPC-style REST API for organizations and sub-organizations, wallets and wallet accounts, raw private keys, users, policies, and authenticators. Every request is cryptographically stamped (P-256 / API-key or passkey signature) and verified before execution.
finops:
- has_sources: true
  method: generated
  name: Turnkey Finops
  primary_unit: ''
  service_category: Security and Identity
  slug: turnkey-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/turnkey.png
layout: provider
modified: '2026-06-20'
name: Turnkey
nav: Providers
network: true
overview: 'Turnkey publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Organizations API, Private Keys API, Signing API, and 2 more. Tagged areas include Cryptocurrency, Wallets, Key Management, Signing, and Secure Enclaves.


  The Turnkey catalog on APIs.io includes 1 Spectral governance ruleset.


  Turnkey''s developer surface includes authentication, documentation, and 10 more developer resources.'
plans:
- name: Turnkey Plans Pricing
  plan_count: 4
  slug: turnkey-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 5
  name: Turnkey Rate Limits
  slug: turnkey-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Turnkey API Rules
  rule_count: 58
  severity_counts:
    error: 53
    hint: 0
    info: 2
    warn: 3
  slug: turnkey-rules
score:
  band: thin
  composite: 31.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 19.5
      score: 18.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.96
  coverage:
    artifact_dirs: 16
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 54.9
    developer_ergonomics: 29.1
    discoverability: 66.1
    operational_transparency: 21.4
  previous_composite: 31.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/turnkey/turnkey-2026-06-20T195835.png
security:
- kind: authentication
  name: Turnkey Authentication
  slug: turnkey-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Turnkey Domain Security
  slug: turnkey-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Turnkey Vulnerability Disclosure
  slug: turnkey-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: turnkey
tags:
- Cryptocurrency
- Wallets
- Key Management
- Signing
- Secure Enclaves
website: https://www.turnkey.com
---
