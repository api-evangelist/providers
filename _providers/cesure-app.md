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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cesure-app/llms/cesure-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cesure-app-llms.txt
- group: other
  href: https://artifacts.apis.io/cesure-app/hosts/cesure-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cesure-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cesure.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cesure.app/privacy
- group: auth
  href: https://artifacts.apis.io/cesure-app/security/cesure-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cesure-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cesure.app/
- group: commercial
  href: https://artifacts.apis.io/cesure-app/terms/cesure-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cesure-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cesure-app/privacy/cesure-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cesure-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cesure-app/eligibility/cesure-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cesure-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cesure-app/ai-preferences/cesure-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cesure-app-ai-preferences.yml
coverage:
  checked: '2026-11-03'
  detail: Provider offers an MCP endpoint but disallows GET; POST required and blocked by 405, preventing contract retrieval.
  evidence:
  - status: 405
    url: https://api.cesure.app/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-03'
description: Cesure is a web‑based guitar tab editor that leverages AI transcription to convert audio into editable tablature, standard notation, and piano roll views. Users can collaborate in real time, tune, loop, and export scores as printable PDFs. The platform offers a rich editing experience directly in the browser, supporting audio import, AI‑driven transcription, and various playback features.
image: https://cesure.app/favicon.ico
layout: provider
modified: '2026-11-03'
name: Cesure
nav: Providers
network: true
overview: Cesure is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Guitar, Artificial Intelligence, Web App, and Collaboration.
random_paper: 13
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.45
      facet: regulatory
      mean: 15.1
      score: 12.1
      weight: 0.15
    base: 11.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cesure-app/cesure-app-2026-12-08T195744.png
security:
- kind: domain-security
  name: Cesure Domain Security
  slug: cesure-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cesure-app
tags:
- Music
- Guitar
- Artificial Intelligence
- Web App
- Collaboration
website: https://cesure.app/
---
