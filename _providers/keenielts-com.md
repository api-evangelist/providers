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
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: true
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
  score: 6.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/keenielts-com/llms/keenielts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keenielts-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/keenielts-com/well-known/keenielts-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keenielts-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/keenielts-com/hosts/keenielts-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keenielts-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/keenielts-com/vendors/keenielts-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keenielts-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.keenielts.com/
- group: auth
  href: https://artifacts.apis.io/keenielts-com/security/keenielts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keenielts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://keenielts.com/
- group: company
  title: ''
  type: About
  url: https://keenielts.com/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://keenielts.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://keenielts.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://keenielts.com/contact
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://keenielts.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-13'
  detail: Documentation page https://keenielts.com/api returns HTML with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://keenielts.com/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-13'
description: KeenIELTS provides free IELTS practice tests and model answers to help test‑takers prepare for the International English Language Testing System. The site offers a range of practice materials, including reading, writing, listening and speaking exercises, with detailed explanations and scoring guides. It aims to make high‑quality IELTS preparation accessible to anyone worldwide, supporting learners in achieving higher band scores.
image: https://keenielts.com/og-default.png?v=2
layout: provider
modified: '2026-11-13'
name: KeenIELTS
nav: Providers
network: true
overview: KeenIELTS is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Test Preparation, IELTS, Language Learning, and Free Resources.
random_paper: 8
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.43
      facet: regulatory
      mean: 18.4
      score: 2.2
      weight: 0.15
    base: 9.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.3
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 6.3
    discoverability: 66.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keenielts-com/keenielts-com-2026-12-08T222551.png
security:
- kind: domain-security
  name: KeenIELTS Domain Security
  slug: keenielts-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: keenielts-com
tags:
- Education
- Test Preparation
- IELTS
- Language Learning
- Free Resources
website: https://keenielts.com/
---
