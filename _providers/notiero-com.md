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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/notiero-com/llms/notiero-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notiero-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/notiero-com/well-known/notiero-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notiero-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/notiero-com/hosts/notiero-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notiero-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/notiero-com/vendors/notiero-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notiero-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/notiero-com/security/notiero-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notiero-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notiero.com/
- group: company
  title: ''
  type: Blog
  url: https://notiero.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notiero.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notiero.com/terms/
- group: operate
  title: ''
  type: Contact
  url: https://notiero.com/contact/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://notiero.com/mcp
  - status: 200
    url: https://notiero.com/
  reason: partner-login
  state: gated
created: '2026-11-19'
description: Notiero is a free, web‑based notes application focused on simplicity and privacy. It automatically saves every keystroke, works offline, and requires no sign‑up. Targeted at students, language learners, and anyone who wants a quiet place to jot thoughts, it offers features like flashcard creation, quizzes, and optional password‑protected notes. A paid Plus plan adds AI credits, but the core app remains completely free and open to all users.
image: https://notiero.com/og-image.png
layout: provider
modified: '2026-11-19'
name: Notiero
nav: Providers
network: true
overview: 'Notiero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Notes, Productivity, Education, Free, and Web App.


  Notiero''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 18.4
      score: 15.2
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.92
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Notiero Domain Security
  slug: notiero-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notiero-com
tags:
- Notes
- Productivity
- Education
- Free
- Web App
website: https://notiero.com/
---
