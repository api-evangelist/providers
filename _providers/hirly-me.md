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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hirly-me/llms/hirly-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hirly-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/hirly-me/well-known/hirly-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hirly-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/hirly-me/hosts/hirly-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hirly-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/hirly-me/vendors/hirly-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hirly-me-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.hirly.me/auth/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Hirly-Me
- group: auth
  href: https://artifacts.apis.io/hirly-me/security/hirly-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hirly-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hirly.me/
coverage:
  checked: '2026-11-11'
  detail: Documentation pages are served as JavaScript-rendered HTML with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://app.hirly.me/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-11'
description: Hirly provides an AI‑powered job application platform that scores roles, tailors resumes and cover letters, and automates the submission process to major ATS systems like Greenhouse, Lever, Ashby and Workday. Users can discover jobs that fit their profile, receive detailed scoring, and choose to manually submit or enable autonomous apply with full consent. Hirly offers a free tier for discovery and scoring, with a Pro plan at $49/month for unlimited applications and advanced features.
image: https://hirly.me/images/favicon/android-chrome-512x512.png
layout: provider
modified: '2026-11-11'
name: Hirly
nav: Providers
network: true
overview: Hirly is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Job Search, Resume Tailoring, ATS Autofill, and Career Tools.
random_paper: 7
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 7.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 5.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hirly-me/hirly-me-2026-12-08T214748.png
security:
- kind: domain-security
  name: Hirly Domain Security
  slug: hirly-me-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hirly-me
tags:
- Job Search
- Resume Tailoring
- ATS Autofill
- Career Tools
website: https://hirly.me/
---
