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
- description: ResumeMD provides resume building and AI assistance APIs as documented on the developer portal.
  name: ResumeMD API
  slug: resumemd-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/resumemd-pro/plans/resumemd-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/resumemd-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/resumemd-pro/conformance/resumemd-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/resumemd-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/resumemd-pro/llms/resumemd-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/resumemd-pro-llms.txt
- group: other
  href: https://artifacts.apis.io/resumemd-pro/hosts/resumemd-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/resumemd-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/resumemd-pro/vendors/resumemd-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/resumemd-pro-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://resumemd.pro/prompts/for/registered-nurse
- group: start
  title: ''
  type: DeveloperPortal
  url: https://resumemd.pro/for/developers
- group: auth
  href: https://artifacts.apis.io/resumemd-pro/security/resumemd-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/resumemd-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://resumemd.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://resumemd.pro/guide
- group: operate
  title: ''
  type: Support
  url: https://resumemd.pro/faq
- group: company
  title: ''
  type: Blog
  url: https://resumemd.pro/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://resumemd.pro/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://resumemd.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://resumemd.pro/privacy
coverage:
  checked: '2026-11-23'
  detail: Developer portal provides HTML docs but no machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 200
    url: https://resumemd.pro/for/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: ResumeMD is a free online resume builder that lets users paste AI‑generated Markdown text, choose from 32 ATS‑friendly templates, and export an interview‑ready PDF in about 60 seconds. It works with ChatGPT, Claude, Gemini and other AI tools, stores data locally in the browser, and offers optional cloud sync and additional features in a paid Pro plan.
image: https://resumemd.pro/og-image.png
layout: provider
modified: '2026-11-23'
name: ResumeMD
nav: Providers
network: true
overview: 'ResumeMD is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Resume Builder, Markdown editor, ATS-friendly Templates, PDF Export, and Multilingual Support.


  ResumeMD''s developer surface includes signup flow, documentation, support, engineering blog, pricing, and 10 more developer resources.'
plans:
- name: ResumeMD Plans Pricing
  plan_count: 2
  slug: resumemd-pro-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 24.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 24.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.42
  coverage:
    artifact_dirs: 12
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.4
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ResumeMD Domain Security
  slug: resumemd-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: resumemd-pro
tags:
- Resume Builder
- Markdown editor
- ATS-friendly Templates
- PDF Export
- Multilingual Support
website: https://resumemd.pro/
---
