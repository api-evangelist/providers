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
- description: API for Roleora's AI-powered mock interview platform, providing endpoints for interview sessions, resume generation, and feedback.
  name: Roleora API
  slug: roleora-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/roleora-com/plans/roleora-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roleora-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/roleora-com/changelog/roleora-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/roleora-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/roleora-com/llms/roleora-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roleora-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/roleora-com/well-known/roleora-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/roleora-com-security.txt
- group: agent
  href: https://artifacts.apis.io/roleora-com/well-known/roleora-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/roleora-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/roleora-com/hosts/roleora-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roleora-com-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.roleora.com/signup
- group: auth
  title: ''
  type: Security
  url: https://roleora.com/security/
- group: docs
  title: ''
  type: Documentation
  url: https://roleora.com/docs/mcp/
- group: operate
  title: ''
  type: ChangeLog
  url: https://roleora.com/whats-new/
- group: auth
  href: https://artifacts.apis.io/roleora-com/security/roleora-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/roleora-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/roleora-com/security/roleora-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roleora-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roleora.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://roleora.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roleora.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roleora.com/privacy/
coverage:
  checked: '2026-11-23'
  detail: API endpoints require authentication and no public contract is available.
  evidence:
  - status: 401
    url: https://api.roleora.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-23'
description: Roleora provides an AI-powered mock interview platform for job seekers in India, offering practice sessions in English and Hinglish, generating resumes, and delivering personalized feedback through its virtual assistant Meera. The service helps users prepare for real interviews by simulating realistic questions and evaluating responses, aiming to improve confidence and interview performance across various industries.
image: https://roleora.com/og.png?v=20261105
layout: provider
modified: '2026-11-23'
name: Roleora
nav: Providers
network: true
overview: 'Roleora is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Interview, Mock Interview, Resume Builder, and Roleora.


  Roleora''s developer surface includes changelog, signup flow, documentation, pricing, and 12 more developer resources.'
plans:
- name: Roleora Plans Pricing
  plan_count: 8
  slug: roleora-com-plans-pricing
random_paper: 0
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 15.1
      score: 25.5
      weight: 0.15
    base: 24.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 23.8
  previous_composite: 26.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Roleora Domain Security
  slug: roleora-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Roleora Vulnerability Disclosure
  slug: roleora-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: roleora-com
tags:
- Artificial Intelligence
- Interview
- Mock Interview
- Resume Builder
- Roleora
website: https://roleora.com/
---
