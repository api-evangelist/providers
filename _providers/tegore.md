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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/tegore/hosts/tegore-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tegore-hosts.yml
- group: other
  href: https://artifacts.apis.io/tegore/vendors/tegore-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tegore-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tegore/security/tegore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tegore-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tegore.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tegore.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tegore.ai/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.tegore.ai/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.tegore.ai/privacy
coverage:
  checked: '2026-12-24'
  detail: Tegore's site (tegore.ai) links only Terms, Privacy and a contact address with no docs, pricing or developer pages; the only machine surface, api.tegore.ai, is the web app's undocumented FastAPI backend whose root identifies itself as 'Spanish B2 Demo - Unified API' and whose auto-generated openapi.json names no Tegore server, title or contact, so it was recorded as observed and not saved as a Tegore contract.
  evidence:
  - status: 200
    url: https://www.tegore.ai/
  - status: 200
    url: https://api.tegore.ai/
  - status: 200
    url: https://api.tegore.ai/openapi.json
  - status: 404
    url: https://www.tegore.ai/pricing
  - status: 404
    url: https://tegore.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Tegore is a Y Combinator-backed (Spring 2025) San Francisco education startup building Noor, an AI-powered math tutor for grade 6-12 students that follows the school curriculum for courses such as Algebra I and Algebra II. Students learn with Noor in the browser at app.tegore.ai, and teachers use it in California classrooms with class codes, lesson assignment and progress views. Tegore publishes no public developer API or documentation.
image: https://www.tegore.ai/tegore-logo-transparent.png
layout: provider
modified: '2026-12-24'
name: Tegore
nav: Providers
network: true
overview: Tegore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Tutor, Education, EdTech, K-12, and Math.
plans:
- name: Tegore Plans Pricing
  plan_count: 0
  slug: tegore-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Tegore Rate Limits
  slug: tegore-rate-limits
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.37
      facet: regulatory
      mean: 18.4
      score: 15.9
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tegore Domain Security
  slug: tegore-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tegore
tags:
- AI Tutor
- Education
- EdTech
- K-12
- Math
- Artificial Intelligence
- Y Combinator
website: https://tegore.ai/
---
