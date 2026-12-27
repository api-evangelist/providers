---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: flavored
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 1
  name: Proofable Agentic Access
  operation_count: 21
  slug: proofable-me-agentic-access
  summary_line: 21 operations · 10 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.proofable.me
  baseurl_source: declared
  description: Import agents and run agent chat turns.
  name: Proofable Agents API
  slug: proofable-me-agents-api
- baseURL: https://api.proofable.me
  baseurl_source: declared
  description: Gate access on proofs and fulfill paid listings.
  name: Proofable Gates API
  slug: proofable-me-gates-api
- baseURL: https://api.proofable.me
  baseurl_source: declared
  description: Service status.
  name: Proofable Health API
  slug: proofable-me-health-api
- baseURL: https://api.proofable.me
  baseurl_source: declared
  description: Pricing and payment methods.
  name: Proofable Payments API
  slug: proofable-me-payments-api
- baseURL: https://api.proofable.me
  baseurl_source: declared
  description: Profile usage.
  name: Proofable Profile API
  slug: proofable-me-profile-api
- baseURL: https://api.proofable.me
  baseurl_source: declared
  description: Read, check and revoke proofs.
  name: Proofable Proofs API
  slug: proofable-me-proofs-api
- baseURL: https://api.proofable.me
  baseurl_source: declared
  description: Run a check and create a proof.
  name: Proofable Verification API
  slug: proofable-me-verification-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/proofable-me/agentic-access/proofable-me-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/proofable-me-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/proofable-me/rate-limits/proofable-me-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proofable-me-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proofable-me/plans/proofable-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proofable-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proofable-me/rules/proofable-me-rules.yml
  title: ''
  type: Spectral
  url: rules/proofable-me-rules.yml
- group: design
  href: https://artifacts.apis.io/proofable-me/json-ld/proofable-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/proofable-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/proofable-me/vocabulary/proofable-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proofable-me-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/proofable-me/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/proofable-me/data-model/proofable-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/proofable-me-data-model.yml
- group: operate
  href: https://artifacts.apis.io/proofable-me/changelog/proofable-me-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proofable-me-changelog.yml
- group: auth
  href: https://artifacts.apis.io/proofable-me/authentication/proofable-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proofable-me-authentication.yml
- group: design
  href: https://artifacts.apis.io/proofable-me/errors/proofable-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/proofable-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/proofable-me/conformance/proofable-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proofable-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proofable-me/llms/proofable-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proofable-me-llms.txt
- group: other
  href: https://artifacts.apis.io/proofable-me/a2a/proofable-me-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/proofable-me-a2a.yml
- group: auth
  href: https://artifacts.apis.io/proofable-me/well-known/proofable-me-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/proofable-me-security.txt
- group: agent
  href: https://artifacts.apis.io/proofable-me/well-known/proofable-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proofable-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/proofable-me/hosts/proofable-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/proofable-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/proofable-me/vendors/proofable-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/proofable-me-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.proofable.me/learn/legal/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://proofable.me/benchmarks/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.proofable.me/learn/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/proofable
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.proofable.me/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.proofable.me/mcp/setup
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.proofable.me`
- group: docs
  title: ''
  type: APIReference
  url: https://dev.api.proofable.me/
- group: auth
  href: https://artifacts.apis.io/proofable-me/security/proofable-me-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/proofable-me-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/proofable-me/security/proofable-me-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/proofable-me-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/proofable-me/security/proofable-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proofable-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proofable.me/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.proofable.me/
- group: commercial
  title: ''
  type: Pricing
  url: https://proofable.me/pricing
- group: company
  title: ''
  type: Blog
  url: https://proofable.me/blog
- group: operate
  title: ''
  type: Support
  url: https://proofable.me/contact
created: '2026-11-21'
description: Proofable provides AI agent identity and authorization services, enabling applications to verify who an AI tool is and what it is permitted to do. By storing proof of identity decisions, Proofable helps prevent fraud and ensures compliance with emerging regulations. The platform offers a free tier for developers and integrates with major AI models and tools, supporting secure, auditable AI workflows across enterprises and startups alike.
image: https://proofable.me/og/site?v=23-site
json_schemas:
- name: ProofsByWalletResponse
  property_count: 3
  slug: proofable-me-proofs-by-wallet-response
- name: StandardizeRequest
  property_count: 7
  slug: proofable-me-standardize-request
- name: StandardizeResponse
  property_count: 2
  slug: proofable-me-standardize-response
- name: VerificationAcceptedResponse
  property_count: 4
  slug: proofable-me-verification-accepted-response
- name: VerificationRequest
  property_count: 11
  slug: proofable-me-verification-request
- name: VerificationStatusBatchResponse
  property_count: 3
  slug: proofable-me-verification-status-batch-response
jsonld:
- class_count: 29
  name: Proofable Me Context
  property_count: 90
  slug: proofable-me-context
layout: provider
modified: '2026-11-21'
name: Proofable
nav: Providers
network: true
overview: 'Proofable publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Agents API, Gates API, Health API, and 4 more. Tagged areas include AI Agents, Identity, Authorization, and Proof Layer.


  The Proofable catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Proofable''s developer surface includes changelog, authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 27 more developer resources.'
plans:
- name: Proofable Plans Pricing
  plan_count: 3
  slug: proofable-me-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 11
  name: Proofable Rate Limits
  slug: proofable-me-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Proofable API Rules
  rule_count: 70
  severity_counts:
    error: 63
    hint: 0
    info: 2
    warn: 5
  slug: proofable-me-rules
score:
  band: strong
  composite: 57.0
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
    base: 54.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.03
  coverage:
    artifact_dirs: 26
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 59.5
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 57.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 14.3
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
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
security:
- kind: authentication
  name: Proofable Authentication
  slug: proofable-me-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Proofable Domain Security
  slug: proofable-me-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Proofable Vulnerability Disclosure
  slug: proofable-me-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Proofable Trust Center
  slug: proofable-me-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: proofable-me-check-proof
  slug: proofable-me-check-proof
  url: https://artifacts.apis.io/proofable-me/skills/proofable-me-check-proof.md
- name: proofable-me-gate-fulfillment
  slug: proofable-me-gate-fulfillment
  url: https://artifacts.apis.io/proofable-me/skills/proofable-me-gate-fulfillment.md
- name: proofable-me-verify-document
  slug: proofable-me-verify-document
  url: https://artifacts.apis.io/proofable-me/skills/proofable-me-verify-document.md
slug: proofable-me
tags:
- AI Agents
- Identity
- Authorization
- Proof Layer
website: https://proofable.me/
---
