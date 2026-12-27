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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Pithflow dictation and transcription services
  name: Pithflow API
  slug: pithflow-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/pithflow-com/plans/pithflow-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pithflow-com-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://pithflow.com/privacy/
- group: agent
  href: https://artifacts.apis.io/pithflow-com/llms/pithflow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pithflow-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/pithflow-com/well-known/pithflow-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/pithflow-com-security.txt
- group: agent
  href: https://artifacts.apis.io/pithflow-com/well-known/pithflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pithflow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pithflow-com/hosts/pithflow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pithflow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pithflow-com/vendors/pithflow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pithflow-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pithflow.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pithflow.com/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://pithflow.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://pithflow.com/auth/signin/
- group: company
  title: ''
  type: Blog
  url: https://pithflow.com/blog/
- group: auth
  href: https://artifacts.apis.io/pithflow-com/security/pithflow-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pithflow-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pithflow-com/security/pithflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pithflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pithflow.com/
coverage:
  checked: '2026-11-21'
  detail: Developer portal provides HTML documentation but no machine‑readable OpenAPI or other contract is published.
  evidence:
  - status: 200
    url: https://pithflow.com/use-cases/coding/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Pithflow provides AI-powered dictation for Windows, Remote Desktop, and other desktop applications. Users can speak to generate clean, ready‑to‑send text in tools like Microsoft Word, Outlook, Slack, and Discord. The platform offers products for real‑time meeting transcription, note‑taking, and AI‑enhanced cleanup, supporting multiple languages and integration with popular video‑conference services. Founded by bilingual entrepreneur Jesús Zamudio, Pithflow serves professionals such as doctors, lawyers, and remote teams, delivering a cloud‑based solution that runs on Windows, macOS, and various virtual desktop environments.
image: https://pithflow.com/og.png?v=2026-11-half-and-half-b
layout: provider
modified: '2026-11-21'
name: Pithflow
nav: Providers
network: true
overview: 'Pithflow is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Dictation, Productivity, Remote Desktop, and Collaboration.


  Pithflow''s developer surface includes pricing, engineering blog, and 13 more developer resources.'
plans:
- name: Pithflow Plans Pricing
  plan_count: 6
  slug: pithflow-com-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 21.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.95
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.9
  provenance:
    mcp: derived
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
- kind: domain-security
  name: Pithflow Domain Security
  slug: pithflow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pithflow Vulnerability Disclosure
  slug: pithflow-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: pithflow-com
tags:
- Artificial Intelligence
- Dictation
- Productivity
- Remote Desktop
- Collaboration
website: https://pithflow.com/
---
