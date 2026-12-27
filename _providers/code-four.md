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
  href: https://artifacts.apis.io/code-four/llms/code-four-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/code-four-llms.txt
- group: other
  href: https://artifacts.apis.io/code-four/hosts/code-four-hosts.yml
  title: ''
  type: Hosts
  url: hosts/code-four-hosts.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.codefour.us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.codefour.us/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.codefour.us/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.codefour.us/press
- group: start
  title: ''
  type: Login
  url: https://app.codefour.us/signin
- group: company
  title: ''
  type: Blog
  url: https://www.codefour.us/blog
- group: docs
  title: ''
  type: Documentation
  url: https://help.codefour.us/
- group: auth
  href: https://artifacts.apis.io/code-four/security/code-four-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/code-four-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codefour.us/
coverage:
  checked: '2026-12-14'
  detail: OpenAPI endpoints on the main domain return 301 redirects and no spec, and no documentation host provides a machine‑readable contract.
  evidence:
  - status: 301
    url: https://codefour.us/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-14'
description: Code Four builds AI-powered tools for law enforcement, turning body‑camera video and case files into draft police reports, searchable video insights, mobile field capture, digital evidence search, and investigative intelligence, all with source‑linked traceability.
image: https://www.codefour.us/codefour/branding/code-four-link-preview.png
layout: provider
modified: '2026-12-14'
name: Code Four
nav: Providers
network: true
overview: 'Code Four is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Law Enforcement, Police, and Video Analytics.


  Code Four''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 14.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Code Four Domain Security
  slug: code-four-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: code-four
tags:
- Company
- Artificial Intelligence
- Law Enforcement
- Police
- Video Analytics
- Digital Evidence
website: https://codefour.us/
---
