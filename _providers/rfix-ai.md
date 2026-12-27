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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API-driven dataset generation for RF signal simulation platform.
  name: RFix API
  slug: rfix-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/rfix-ai/changelog/rfix-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/rfix-ai-changelog.yml
- group: agent
  href: https://artifacts.apis.io/rfix-ai/llms/rfix-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rfix-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/rfix-ai/hosts/rfix-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rfix-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/rfix-ai/vendors/rfix-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rfix-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rfix.ai/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rfix.ai/privacy.html
- group: operate
  title: ''
  type: ChangeLog
  url: https://rfix.ai/changelog/
- group: auth
  href: https://artifacts.apis.io/rfix-ai/security/rfix-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rfix-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rfix.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rfix.ai/product/
- group: operate
  title: ''
  type: Support
  url: https://rfix.ai/contact/
- group: start
  title: ''
  type: SignUp
  url: https://rfix.ai/login
coverage:
  checked: '2026-11-23'
  detail: Product page loads a JavaScript app with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://rfix.ai/product/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: RFix Ltd provides a terrain-aware RF signal simulation platform that enables users to design, test, and validate RF hardware, DSP algorithms, and communication scenarios. The web‑based interface offers a library of signal nodes, AI‑driven agents, and synthetic RFML datasets for aerospace, aviation, maritime, and telecom use‑cases. RFix is recognized by Hello Tomorrow and focuses on deep‑tech solutions for modern RF challenges.
image: https://rfix.ai/og/rfix-platform.png
layout: provider
modified: '2026-11-23'
name: RFix Ltd
nav: Providers
network: true
overview: 'RFix Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, RF, Simulation, Artificial Intelligence, and Deep Tech.


  RFix Ltd''s developer surface includes changelog, documentation, support, signup flow, and 8 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 16.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.71
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: RFix Ltd Domain Security
  slug: rfix-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: rfix-ai
tags:
- Company
- RF
- Simulation
- Artificial Intelligence
- Deep Tech
website: https://rfix.ai/
---
