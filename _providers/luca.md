---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/luca/plans/luca-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/luca-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/luca/llms/luca-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/luca-llms.txt
- group: other
  href: https://artifacts.apis.io/luca/hosts/luca-hosts.yml
  title: ''
  type: Hosts
  url: hosts/luca-hosts.yml
- group: other
  href: https://artifacts.apis.io/luca/vendors/luca-vendors.yml
  title: ''
  type: Vendors
  url: vendors/luca-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://luca.ai/terms
- group: start
  title: ''
  type: Sandbox
  url: https://luca.ai/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://luca.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://luca.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://luca.ai/blog
- group: auth
  href: https://artifacts.apis.io/luca/security/luca-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/luca-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://luca.ai/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://luca.ai/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-06'
description: Luca provides an AI‑powered reading specialist platform for K‑12 students, educators, families and tutoring programs. Leveraging speech‑recognition, adaptive learning paths, and personalized story generation, Luca helps scale literacy interventions without adding staff. The service offers virtual school support, after‑school programs, and tools for tutors, families, and homeschoolers, delivering real‑time diagnostic assessments and customized content to improve reading outcomes.
image: https://luca.ai/images/og-image.png
layout: provider
modified: '2026-12-06'
name: Luca
nav: Providers
network: true
overview: 'Luca is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Education, Artificial Intelligence, Reading, and Literacy.


  Luca''s developer surface includes sandbox, pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Luca Plans Pricing
  plan_count: 4
  slug: luca-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 18.4
      score: 10.0
      weight: 0.15
    base: 17.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/luca/luca-2026-12-08T225444.png
security:
- kind: domain-security
  name: Luca Domain Security
  slug: luca-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: luca
tags:
- Company
- Education
- Artificial Intelligence
- Reading
- Literacy
website: https://luca.ai/
---
