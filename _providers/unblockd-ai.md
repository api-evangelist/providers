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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Unblockd platform, documented at the Guides page.
  name: Unblockd API
  slug: unblockd-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/unblockd-ai/plans/unblockd-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unblockd-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/unblockd-ai/changelog/unblockd-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unblockd-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/unblockd-ai/authentication/unblockd-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unblockd-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/unblockd-ai/llms/unblockd-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unblockd-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/unblockd-ai/well-known/unblockd-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/unblockd-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/unblockd-ai/well-known/unblockd-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unblockd-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/unblockd-ai/hosts/unblockd-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unblockd-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/unblockd-ai/vendors/unblockd-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unblockd-ai-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://unblockd.ai/changelog
- group: auth
  href: https://artifacts.apis.io/unblockd-ai/security/unblockd-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unblockd-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unblockd-ai/security/unblockd-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unblockd-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unblockd.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://unblockd.ai/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://unblockd.ai/help/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://unblockd.ai/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unblockd.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unblockd.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://unblockd.ai/help
- group: auth
  title: ''
  type: Security
  url: https://unblockd.ai/security
coverage:
  checked: '2026-11-27'
  detail: Guides page loads via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://unblockd.ai/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-27'
description: Unblockd provides an AI‑assisted project‑management platform that helps teams clear blockers, get stakeholder approvals, and integrate with dozens of work tools. It offers a free‑trial, per‑teammate pricing, and AI agents that can draft updates, gather evidence, and interact with integrations like Jira, Asana, GitHub, and more. The service emphasizes privacy, does not sell data, and includes robust security and compliance features.
image: https://unblockd.ai/opengraph-image
layout: provider
modified: '2026-11-27'
name: Unblockd
nav: Providers
network: true
overview: 'Unblockd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Project Management, Integration, Privacy, and Security.


  Unblockd''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, support, and 13 more developer resources.'
plans:
- name: Unblockd Plans Pricing
  plan_count: 4
  slug: unblockd-ai-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 29.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 28.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.66
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.7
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
  name: Unblockd Authentication
  slug: unblockd-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Unblockd Domain Security
  slug: unblockd-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Unblockd Vulnerability Disclosure
  slug: unblockd-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: unblockd-ai
tags:
- Artificial Intelligence
- Project Management
- Integration
- Privacy
- Security
website: https://unblockd.ai/
---
