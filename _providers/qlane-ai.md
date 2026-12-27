---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Qlane provides an AI‑powered QA platform with a developer API documented at the gateway.
  name: Qlane API
  slug: qlane-api
- description: 'Qlane API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-22); not the provider''s own document.'
  name: Qlane API
  slug: qlane-ai-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/qlane-ai/plans/qlane-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qlane-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/qlane-ai/rules/qlane-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/qlane-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/qlane-ai/vocabulary/qlane-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qlane-ai-vocabulary.yml
- group: auth
  title: ''
  type: Compliance
  url: https://qlane.ai/security
- group: design
  href: https://artifacts.apis.io/qlane-ai/conformance/qlane-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qlane-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qlane-ai/llms/qlane-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qlane-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/qlane-ai/a2a/qlane-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/qlane-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/qlane-ai/well-known/qlane-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qlane-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/qlane-ai/hosts/qlane-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qlane-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/qlane-ai/vendors/qlane-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qlane-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://qlane.ai/security
- group: start
  title: ''
  type: Login
  url: https://qlane.ai/sign-in
- group: operate
  title: ''
  type: ChangeLog
  url: https://qlane.ai/changelog
- group: auth
  href: https://artifacts.apis.io/qlane-ai/security/qlane-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/qlane-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/qlane-ai/security/qlane-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/qlane-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/qlane-ai/security/qlane-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qlane-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qlane.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.qlane.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://gateway.qlane.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.qlane.ai/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://qlane.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qlane.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qlane.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://qlane.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/qlaneai
coverage:
  checked: '2026-11-22'
  detail: Docs are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://gateway.qlane.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: Qlane provides an AI-powered QA platform that automatically runs end‑to‑end tests on pull requests in a real browser environment. It boots the application from the repository, executes comprehensive functional tests, and posts detailed bug reports directly on the pull request, including steps to reproduce and evidence links. The service aims to accelerate development cycles, improve code quality, and reduce manual testing effort for software teams.
image: https://qlane.ai/opengraph-image
layout: provider
modified: '2026-11-22'
name: Qlane
nav: Providers
network: true
overview: 'Qlane is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI QA, Pull Request Testing, and Sandbox Testing.


  The Qlane catalog on APIs.io includes 1 Spectral governance ruleset.


  Qlane''s developer surface includes changelog, documentation, API reference, getting-started guide, pricing, support, and 19 more developer resources.'
plans:
- name: Qlane Plans Pricing
  plan_count: 4
  slug: qlane-ai-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: Qlane API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: qlane-ai-rules
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    base: 35.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.33
  coverage:
    artifact_dirs: 17
    catalog_earned: 44.8
    catalog_earned_first_party: 12.0
    catalog_gap: 70.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 35.6
    contract_quality: 10.7
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qlane Domain Security
  slug: qlane-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Qlane Vulnerability Disclosure
  slug: qlane-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Qlane Trust Center
  slug: qlane-ai-trust-center
  summary_line: GDPR
slug: qlane-ai
tags:
- AI QA
- Pull Request Testing
- Sandbox Testing
website: https://qlane.ai/
---
