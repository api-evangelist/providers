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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/bookend/security/bookend-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bookend-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bookend.ai
- group: company
  title: ''
  type: About
  url: https://www.bookend.ai/about-us
- group: company
  title: ''
  type: Blog
  url: https://www.bookend.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://www.bookend.ai/contact-us
created: '2026-07-17'
description: Bookend AI is a healthcare automation company building a Gastroenterology Practice Automation Platform that combines Payer Policy Intelligence with intelligent workflow automation. Its Universal Policy Library aggregates and interprets prior authorization, eligibility, benefits, and reimbursement requirements from hundreds of medical and pharmacy payers, and its Benefits, Coverage, and Authorization Assistants automate eligibility verification, coverage triage, and prior-authorization creation, submission, and tracking to reduce claim denials, accelerate care, and improve practice margins across specialty pharmacy, infusion, procedures, and imaging service lines. Bookend AI is a Seedcamp portfolio company; this API Evangelist profile was enriched from the company's public website.
image: https://cdn.prod.website-files.com/670467fbde74d71d7606d96b/69f584100a01ffc181694697_Logo.svg
layout: provider
modified: '2026-07-18'
name: Bookend AI
nav: Providers
network: true
overview: 'Bookend AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Prior Authorization, Revenue Cycle Management, and Payer Intelligence.


  Bookend AI''s developer surface includes engineering blog, support, and 3 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 12.1
      score: 3.4
      weight: 0.15
    base: 6.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.92
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/bookend/bookend-2026-07-25T203607.png
security:
- kind: domain-security
  name: Bookend AI Domain Security
  slug: bookend-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bookend
tags:
- Company
- Healthcare
- Prior Authorization
- Revenue Cycle Management
- Payer Intelligence
- Workflow Automation
- Gastroenterology
- Artificial Intelligence
- Specialty Pharmacy
- Health Tech
website: https://bookend.ai
---
