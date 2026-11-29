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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.7
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 20
  human_in_the_loop: 1
  name: Corbado Agentic Access
  operation_count: 29
  slug: corbado-agentic-access
  summary_line: 29 operations · 20 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: Project data exports and download links.
  name: Corbado Exports API
  slug: corbado-exports-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: Manage login identifiers (email, phone, username) attached to a user.
  name: Corbado Identifiers API
  slug: corbado-identifiers-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: Record and query passkey lifecycle events for a user.
  name: Corbado PasskeyEvents API
  slug: corbado-passkeyevents-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: WebAuthn passkey registration and login ceremonies and verification.
  name: Corbado Passkeys API
  slug: corbado-passkeys-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: List and revoke authenticated sessions.
  name: Corbado Sessions API
  slug: corbado-sessions-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: Create and manage end users and their social logins and credentials.
  name: Corbado Users API
  slug: corbado-users-api
- baseURL: https://backendapi.corbado.io/v2
  baseurl_source: declared
  description: Short-lived tokens authorizing Corbado Connect frontend flows.
  name: Corbado Connect Tokens API
  slug: corbado-connect-tokens-api
artifact_total: 24
collections:
- collection_type: open
  name: Corbado Backend ConnectTokens API
  slug: open-corbado-connecttokens-api
- collection_type: open
  name: Corbado Backend ConnectTokens Exports API
  slug: open-corbado-exports-api
- collection_type: open
  name: Corbado Backend ConnectTokens Identifiers API
  slug: open-corbado-identifiers-api
- collection_type: open
  name: Corbado Backend ConnectTokens PasskeyEvents API
  slug: open-corbado-passkeyevents-api
- collection_type: open
  name: Corbado Backend ConnectTokens Passkeys API
  slug: open-corbado-passkeys-api
- collection_type: open
  name: Corbado Backend ConnectTokens Sessions API
  slug: open-corbado-sessions-api
- collection_type: open
  name: Corbado Backend ConnectTokens Users API
  slug: open-corbado-users-api
- collection_type: open
  name: Corbado Backend API
  slug: open-corbado
common:
- group: other
  href: https://artifacts.apis.io/corbado/capabilities/corbado-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/corbado-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/corbado/agentic-access/corbado-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/corbado-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/corbado/security/corbado-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/corbado-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/corbado/security/corbado-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/corbado-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/corbado/security/corbado-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corbado-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/corbado/authentication/corbado-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corbado-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corbado
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corbado
- group: company
  title: ''
  type: Website
  url: https://www.corbado.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.corbado.com
- group: commercial
  href: https://artifacts.apis.io/corbado/plans/corbado-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corbado-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/corbado/rate-limits/corbado-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corbado-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corbado/finops/corbado-finops.yml
  title: ''
  type: FinOps
  url: finops/corbado-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.corbado.com/blog
- group: other
  href: https://artifacts.apis.io/corbado/compliance/corbado-compliance.yml
  title: ''
  type: Attestations
  url: compliance/corbado-compliance.yml
created: '2026-06-20'
description: Corbado is a passkey-first authentication platform that helps companies add WebAuthn passkeys to their products. The Corbado Backend API manages users, login identifiers, sessions, passkeys/credentials, and connect tokens, while passkey intelligence and analytics surface readiness, adoption, and per-user debugging for passwordless rollouts.
finops:
- has_sources: true
  method: generated
  name: Corbado Finops
  primary_unit: ''
  service_category: Identity and Access Management
  slug: corbado-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/corbado.png
layout: provider
modified: '2026-06-20'
name: Corbado
nav: Providers
network: true
overview: 'Corbado publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Exports API, Identifiers API, PasskeyEvents API, and 4 more. Tagged areas include Authentication, Passkeys, WebAuthn, Passwordless, and CIAM.


  The Corbado catalog on APIs.io includes 1 Spectral governance ruleset.


  Corbado''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Corbado Plans Pricing
  plan_count: 4
  slug: corbado-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 3
  name: Corbado Rate Limits
  slug: corbado-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Corbado API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: corbado-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 15.1
      score: 22.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 55.2
    developer_ergonomics: 32.1
    discoverability: 73.2
    operational_transparency: 21.4
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/corbado/corbado-2026-06-20T175018.png
security:
- kind: authentication
  name: Corbado Authentication
  slug: corbado-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Corbado Domain Security
  slug: corbado-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Corbado Vulnerability Disclosure
  slug: corbado-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Corbado Trust Center
  slug: corbado-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: corbado
tags:
- Authentication
- Passkeys
- WebAuthn
- Passwordless
- CIAM
- Identity
website: https://www.corbado.com
---
