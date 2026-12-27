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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GitResume provides a RESTful API for managing resumes, generating PDFs, and accessing analytics.
  name: GitResume API
  slug: gitresume-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/gitresume-co/plans/gitresume-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gitresume-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gitresume-co/conformance/gitresume-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gitresume-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gitresume-co/llms/gitresume-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gitresume-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/gitresume-co/well-known/gitresume-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gitresume-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/gitresume-co/hosts/gitresume-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gitresume-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/gitresume-co/vendors/gitresume-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gitresume-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gitresume.co/terms/
- group: operate
  title: ''
  type: Support
  url: https://gitresume.co/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gitresume.co/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://gitresume.co/docs
- group: auth
  href: https://artifacts.apis.io/gitresume-co/security/gitresume-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gitresume-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gitresume.co/
- group: docs
  title: ''
  type: Documentation
  url: https://gitresume.co/docs/
- group: company
  title: ''
  type: Blog
  url: https://gitresume.co/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://gitresume.co/#pricing
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://gitresume.co/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-10'
description: GitResume is the Resume as Code platform. Write your resume in YAML, push to GitHub, and automatically generate professional PDF and web pages. It offers free and pro plans, custom domains, analytics, and a visual builder, enabling developers to keep resumes version‑controlled and instantly deployable.
image: https://gitresume.co/og.png
layout: provider
modified: '2026-11-10'
name: GitResume
nav: Providers
network: true
overview: 'GitResume is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Resume, YAML, PDF, Web, and Automation.


  GitResume''s developer surface includes support, getting-started guide, documentation, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: GitResume Plans Pricing
  plan_count: 2
  slug: gitresume-co-plans-pricing
random_paper: 36
score:
  band: emerging
  composite: 22.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.56
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.6
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gitresume-co/gitresume-co-2026-12-08T212420.png
security:
- kind: domain-security
  name: GitResume Domain Security
  slug: gitresume-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gitresume-co
tags:
- Resume
- YAML
- PDF
- Web
- Automation
website: https://gitresume.co/
---
