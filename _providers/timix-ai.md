---
access_model:
  confidence: medium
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/timix-ai/plans/timix-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timix-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/timix-ai/changelog/timix-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/timix-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/timix-ai/authentication/timix-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/timix-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/timix-ai/llms/timix-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timix-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/timix-ai/well-known/timix-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/timix-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/timix-ai/well-known/timix-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timix-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/timix-ai/hosts/timix-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timix-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://timix.ai/terms
- group: auth
  title: ''
  type: Security
  url: https://timix.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://timix.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://timix.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://timix.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://timix.ai/tutorials/first-time-setup
- group: docs
  title: ''
  type: Documentation
  url: https://developers.timix.ai/
- group: auth
  href: https://artifacts.apis.io/timix-ai/security/timix-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/timix-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/timix-ai/security/timix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timix-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timix.ai/
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://api.timix.ai/openapi.json
  - status: 404
    url: https://developers.timix.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Timix AI provides an AI‑powered time‑tracking and billing platform for professional services firms. It offers automated time entry, invoicing, project budgeting, and analytics, helping teams capture billable hours accurately and streamline financial workflows. The solution integrates with popular tools, supports multiple pricing models, and includes features such as AI‑driven insights, customizable reports, and a client portal for transparent billing.
image: https://timix.ai/og-default.png
layout: provider
modified: '2026-11-26'
name: Timix AI
nav: Providers
network: true
overview: 'Timix AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Time Tracking, Billing, Artificial Intelligence, Professional Services, and Software-as-a-Service.


  Timix AI''s developer surface includes changelog, authentication, pricing, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Timix AI Plans Pricing
  plan_count: 5
  slug: timix-ai-plans-pricing
random_paper: 2
score:
  band: thin
  composite: 27.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 26.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.85
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Timix AI Authentication
  slug: timix-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Timix AI Domain Security
  slug: timix-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Timix AI Vulnerability Disclosure
  slug: timix-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: timix-ai
tags:
- Time Tracking
- Billing
- Artificial Intelligence
- Professional Services
- Software-as-a-Service
website: https://timix.ai/
---
