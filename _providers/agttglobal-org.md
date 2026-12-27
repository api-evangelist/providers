---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for Rose Bounty platform providing verification, quoting, and receipt services.
  name: Rose Bounty API
  slug: rose-bounty-api
artifact_total: 3
common:
- group: design
  href: https://artifacts.apis.io/agttglobal-org/vocabulary/agttglobal-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agttglobal-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agttglobal-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://rose.agttglobal.org/legal/terms
- group: design
  href: https://artifacts.apis.io/agttglobal-org/conformance/agttglobal-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agttglobal-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agttglobal-org/llms/agttglobal-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agttglobal-org-llms.txt
- group: other
  href: https://artifacts.apis.io/agttglobal-org/a2a/agttglobal-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agttglobal-org-a2a.yml
- group: auth
  href: https://artifacts.apis.io/agttglobal-org/well-known/agttglobal-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agttglobal-org-security.txt
- group: auth
  href: https://artifacts.apis.io/agttglobal-org/well-known/agttglobal-org-rose-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agttglobal-org-rose-security.txt
- group: agent
  href: https://artifacts.apis.io/agttglobal-org/well-known/agttglobal-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agttglobal-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/agttglobal-org/hosts/agttglobal-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agttglobal-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/agttglobal-org/vendors/agttglobal-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agttglobal-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agttglobal-org/security/agttglobal-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agttglobal-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agttglobal-org/security/agttglobal-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agttglobal-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agttglobal.org/
- group: docs
  title: ''
  type: Documentation
  url: https://rose.agttglobal.org/
- group: docs
  title: ''
  type: APIReference
  url: https://agttglobal.org/openapi.json
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agttglobal.org/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agttglobal.org/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/agttglobal-org/terms/agttglobal-org-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agttglobal-org-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agttglobal-org/privacy/agttglobal-org-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agttglobal-org-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agttglobal-org/eligibility/agttglobal-org-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agttglobal-org-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agttglobal-org/ai-preferences/agttglobal-org-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agttglobal-org-ai-preferences.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agttglobal.org/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://rose.agttglobal.org/.well-known/agent-skills/index.json
created: '2026-11-01'
description: Rose Bounty provides independent verification for autonomous transactions, offering a public API that evaluates submitted tasks against agreed acceptance criteria and returns a machine‑readable receipt with a deterministic recommendation. The service records agent identity where available, preserves evidence, and issues immutable receipts without moving funds, enabling secure, transparent verification for payment systems and other automated workflows.
layout: provider
modified: '2026-11-01'
name: Rose Bounty
nav: Providers
network: true
overview: 'Rose Bounty is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Verification, Autonomous, Payments, and Platform.


  Rose Bounty''s developer surface includes documentation, API reference, and 22 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.25
      facet: regulatory
      mean: 19.5
      score: 21.2
      weight: 0.15
    base: 20.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 36.3
    catalog_earned_first_party: 0.0
    catalog_gap: 78.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 8.3
    contract_quality: 0.0
    developer_ergonomics: 22.6
    discoverability: 80.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.0
  provenance:
    conformance: derived
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agttglobal-org/agttglobal-org-2026-12-08T091954.png
security:
- kind: domain-security
  name: Rose Bounty Domain Security
  slug: agttglobal-org-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Rose Bounty Vulnerability Disclosure
  slug: agttglobal-org-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: agttglobal-org
tags:
- Company
- Verification
- Autonomous
- Payments
- Platform
website: https://agttglobal.org/
---
