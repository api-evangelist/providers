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
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/pdflean-com/plans/pdflean-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pdflean-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pdflean-com/changelog/pdflean-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pdflean-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/pdflean-com/llms/pdflean-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pdflean-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/pdflean-com/well-known/pdflean-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pdflean-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/pdflean-com/hosts/pdflean-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pdflean-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/pdflean-com/vendors/pdflean-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pdflean-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pdflean.com/terms
- group: operate
  title: ''
  type: Support
  url: https://pdflean.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://pdflean.com/status
- group: auth
  title: ''
  type: Security
  url: https://pdflean.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pdflean.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pdflean.com/pricing
- group: start
  title: ''
  type: Login
  url: https://pdflean.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://pdflean.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://pdflean.com/docs/changelog/
- group: docs
  title: ''
  type: APIReference
  url: https://pdflean.com/docs/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://pdflean.com/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/pdflean-com/security/pdflean-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pdflean-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pdflean.com/
coverage:
  checked: '2026-11-20'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://pdflean.com/docs/reference/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: PDFLean provides private, local‑first document tools that let you process PDFs directly in your browser while keeping data confidential. The service offers fast, reliable, privacy‑conscious PDF manipulation with optional cloud steps for heavier compute, emphasizing security and user control over documents.
image: https://pdflean.com/og/en.png
layout: provider
modified: '2026-11-20'
name: PDFLean
nav: Providers
network: true
overview: 'PDFLean is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Privacy, Documents, Tool, and Browser.


  PDFLean''s developer surface includes changelog, support, pricing, documentation, API reference, getting-started guide, and 13 more developer resources.'
plans:
- name: PDFLean Plans Pricing
  plan_count: 5
  slug: pdflean-com-plans-pricing
random_paper: 14
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.19
      facet: regulatory
      mean: 15.1
      score: 23.0
      weight: 0.15
    base: 29.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.54
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 55.4
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PDFLean Domain Security
  slug: pdflean-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pdflean-com
tags:
- PDF
- Privacy
- Documents
- Tool
- Browser
website: https://pdflean.com/
---
