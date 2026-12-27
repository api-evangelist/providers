---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: API documented at the Notecube guides page
  name: NoteCube API
  slug: notecube-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/notecube-app/plans/notecube-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notecube-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/notecube-app/llms/notecube-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notecube-app-llms.txt
- group: other
  href: https://artifacts.apis.io/notecube-app/hosts/notecube-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notecube-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/notecube-app/vendors/notecube-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/notecube-app-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://notecube.app/guides/
- group: auth
  href: https://artifacts.apis.io/notecube-app/security/notecube-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notecube-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notecube.app/
- group: commercial
  title: ''
  type: Pricing
  url: https://notecube.app/pricing/
- group: operate
  title: ''
  type: FAQ
  url: https://notecube.app/faq/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notecube.app/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notecube.app/terms/
- group: operate
  title: ''
  type: Support
  url: https://notecube.app/support/
coverage:
  checked: '2026-11-19'
  detail: API documentation is served as a JavaScript‑rendered site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://notecube.app/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: NoteCube provides an AI-powered voice recorder and transcription app for iPhone and Android, enabling real‑time meeting capture, automatic captions, and instant searchable notes. Users can record conversations, receive live captions in multiple languages, and export transcripts to various formats. The platform aims to streamline knowledge sharing for teams, events, and personal use, offering features like QR‑code sharing, multi‑language support, and seamless integration with productivity tools.
image: https://notecube.app/og/en/home.png
layout: provider
modified: '2026-11-19'
name: NoteCube
nav: Providers
network: true
overview: 'NoteCube is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice recorder, Transcription, and Productivity.


  NoteCube''s developer surface includes documentation, pricing, FAQ, support, and 8 more developer resources.'
plans:
- name: NoteCube Plans Pricing
  plan_count: 10
  slug: notecube-app-plans-pricing
random_paper: 19
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 19.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.22
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: NoteCube Domain Security
  slug: notecube-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: notecube-app
tags:
- Company
- Artificial Intelligence
- Voice recorder
- Transcription
- Productivity
- Mobile App
website: https://notecube.app/
---
