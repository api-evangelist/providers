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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 43.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: SnapSweep Agentic Access
  operation_count: 2
  slug: snapsweep-dev-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.snapsweep.dev
  baseurl_source: declared
  description: The Signup API from SnapSweep — 1 operation(s) for signup.
  name: SnapSweep Signup API
  slug: snapsweep-dev-signup-api
- baseURL: https://api.snapsweep.dev
  baseurl_source: declared
  description: The Verify API from SnapSweep — 1 operation(s) for verify.
  name: SnapSweep Verify API
  slug: snapsweep-dev-verify-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/snapsweep-dev/agentic-access/snapsweep-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/snapsweep-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/snapsweep-dev/plans/snapsweep-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/snapsweep-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/snapsweep-dev/rules/snapsweep-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/snapsweep-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/snapsweep-dev/json-ld/snapsweep-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/snapsweep-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/snapsweep-dev/vocabulary/snapsweep-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/snapsweep-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/snapsweep-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/snapsweep-dev/data-model/snapsweep-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/snapsweep-dev-data-model.yml
- group: auth
  href: https://artifacts.apis.io/snapsweep-dev/security/snapsweep-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/snapsweep-dev-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/snapsweep-dev/errors/snapsweep-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/snapsweep-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/snapsweep-dev/conformance/snapsweep-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/snapsweep-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/snapsweep-dev/llms/snapsweep-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/snapsweep-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/snapsweep-dev/well-known/snapsweep-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/snapsweep-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/snapsweep-dev/well-known/snapsweep-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/snapsweep-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/snapsweep-dev/hosts/snapsweep-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/snapsweep-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/snapsweep-dev/vendors/snapsweep-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/snapsweep-dev-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://api.snapsweep.dev/account/login
- group: auth
  href: https://artifacts.apis.io/snapsweep-dev/security/snapsweep-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/snapsweep-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/snapsweep-dev/security/snapsweep-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/snapsweep-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://snapsweep.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://snapsweep.dev/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://snapsweep.dev/pricing
- group: operate
  title: ''
  type: FAQ
  url: https://snapsweep.dev/faq
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://snapsweep.dev/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://snapsweep.dev/terms
created: '2026-11-24'
description: SnapSweep provides a read‑only, real‑browser scanning service for AI agents. It checks public websites by navigating, focusing and hovering without clicking or submitting forms, reporting findings such as broken, suspect, present or untested. The platform offers a free tier with 1,000 credits and paid plans for higher usage, and integrates with tools like Claude Code. SnapSweep aims to help developers ensure site reliability for automated agents.
image: https://snapsweep.dev/assets/og.1cda0ffe.png
jsonld:
- class_count: 1
  name: Snapsweep Dev Context
  property_count: 4
  slug: snapsweep-dev-context
layout: provider
modified: '2026-11-24'
name: SnapSweep
nav: Providers
network: true
overview: 'SnapSweep publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Signup API and Verify API. Tagged areas include Company, Artificial Intelligence, Browser, Monitoring, and Real-World.


  The SnapSweep catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SnapSweep''s developer surface includes documentation, pricing, FAQ, and 21 more developer resources.'
plans:
- name: SnapSweep Plans Pricing
  plan_count: 5
  slug: snapsweep-dev-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: SnapSweep API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: snapsweep-dev-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.9
  coverage:
    artifact_dirs: 19
    catalog_earned: 59.8
    catalog_earned_first_party: 12.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 50.4
    developer_ergonomics: 11.0
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: SnapSweep Domain Security
  slug: snapsweep-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SnapSweep Vulnerability Disclosure
  slug: snapsweep-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: snapsweep-dev-signup-verify
  slug: snapsweep-dev-signup-verify
  url: https://artifacts.apis.io/snapsweep-dev/skills/snapsweep-dev-signup-verify.md
slug: snapsweep-dev
tags:
- Company
- Artificial Intelligence
- Browser
- Monitoring
- Real-World
website: https://snapsweep.dev/
---
