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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/frizzle/plans/frizzle-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frizzle-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/frizzle/llms/frizzle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frizzle-llms.txt
- group: other
  href: https://artifacts.apis.io/frizzle/hosts/frizzle-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frizzle-hosts.yml
- group: other
  href: https://artifacts.apis.io/frizzle/vendors/frizzle-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frizzle-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.frizzle.com/user-auth/register
- group: auth
  href: https://artifacts.apis.io/frizzle/security/frizzle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frizzle-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.frizzle.com
- group: docs
  title: ''
  type: Documentation
  url: https://www.frizzle.com/tutorials
- group: commercial
  title: ''
  type: Pricing
  url: https://www.frizzle.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frizzle.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frizzle.com/terms
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host.
  evidence:
  - status: 404
    url: https://api.frizzle.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Frizzle provides an operating system for classrooms, turning handwritten student work into granular data in real time. It captures math, ELA, science, and essay responses, identifies misconceptions, and offers teachers actionable insights. The platform supports free use for individual teachers, with paid plans for schools, and complies with FERPA and COPPA. Features include handwriting recognition, step‑level feedback, LMS integrations, and analytics to improve learning outcomes across K‑12.
image: https://www.frizzle.com/opengraph-image?0b6caf365ca8c975
layout: provider
modified: '2026-12-16'
name: Frizzle
nav: Providers
network: true
overview: 'Frizzle is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Education, EdTech, Classroom, Handwriting Recognition, and Analytics.


  Frizzle''s developer surface includes signup flow, documentation, pricing, and 8 more developer resources.'
plans:
- name: Frizzle Plans Pricing
  plan_count: 3
  slug: frizzle-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.81
      facet: regulatory
      mean: 18.4
      score: 13.0
      weight: 0.15
    base: 19.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.93
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Frizzle Domain Security
  slug: frizzle-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: frizzle
tags:
- Education
- EdTech
- Classroom
- Handwriting Recognition
- Analytics
website: https://www.frizzle.com
---
