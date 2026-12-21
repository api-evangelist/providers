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
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.8
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Cactus AI support API
  name: Cactus API
  slug: cactus-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/heycactus-ai/plans/heycactus-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heycactus-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/heycactus-ai/conformance/heycactus-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heycactus-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/heycactus-ai/llms/heycactus-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heycactus-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/heycactus-ai/a2a/heycactus-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/heycactus-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/heycactus-ai/well-known/heycactus-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/heycactus-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/heycactus-ai/well-known/heycactus-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heycactus-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/heycactus-ai/hosts/heycactus-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heycactus-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/heycactus-ai/vendors/heycactus-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heycactus-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nou-r
- group: operate
  title: ''
  type: ChangeLog
  url: https://heycactus.ai/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://heycactus.ai/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://heycactus.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/heycactus-ai/security/heycactus-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heycactus-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heycactus-ai/security/heycactus-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heycactus-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://heycactus.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://heycactus.ai/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://heycactus.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heycactus.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heycactus.ai/privacy
- group: auth
  title: ''
  type: Security
  url: https://heycactus.ai/security
- group: company
  title: ''
  type: About
  url: https://heycactus.ai/about
- group: operate
  title: ''
  type: Contact
  url: https://heycactus.ai/contact
created: '2026-11-11'
description: Cactus is an AI help center and support agent that learns a product from its codebase, answers customers live, and keeps its help site and changelog current with every release. It provides developers with an easy-to-integrate AI support solution, offering real-time assistance and automated documentation updates, enhancing product support and developer experience.
image: https://heycactus.ai/images/share.png
layout: provider
modified: '2026-11-11'
name: Cactus
nav: Providers
network: true
overview: 'Cactus is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Support, Help Center, Documentation, and Automation.


  Cactus'' developer surface includes changelog, getting-started guide, API reference, documentation, pricing, and 17 more developer resources.'
plans:
- name: Cactus Plans Pricing
  plan_count: 2
  slug: heycactus-ai-plans-pricing
random_paper: 16
score:
  band: thin
  composite: 26.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 24.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.36
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 83.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.4
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/heycactus-ai/heycactus-ai-2026-12-08T214515.png
security:
- kind: domain-security
  name: Cactus Domain Security
  slug: heycactus-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: Cactus Vulnerability Disclosure
  slug: heycactus-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: heycactus-ai
tags:
- Artificial Intelligence
- Support
- Help Center
- Documentation
- Automation
- Company
website: https://heycactus.ai/
---
