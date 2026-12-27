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
- description: API for Innernote platform providing content generation and scheduling features.
  name: Innernote API
  slug: innernote-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/innernote-space/plans/innernote-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/innernote-space-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/innernote-space/llms/innernote-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innernote-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/innernote-space/well-known/innernote-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/innernote-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/innernote-space/hosts/innernote-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/innernote-space-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.innernote.space/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.innernote.space/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.innernote.space/pricing
- group: start
  title: ''
  type: Login
  url: https://www.innernote.space/login
- group: company
  title: ''
  type: Blog
  url: https://www.innernote.space/blog
- group: auth
  href: https://artifacts.apis.io/innernote-space/security/innernote-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innernote-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://innernote.space/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts found on any discovered host.
  evidence:
  - status: 0
    url: https://api.innernote.space/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Innernote is a SaaS platform that helps professionals generate LinkedIn posts in their own voice using AI. It offers tools for content planning, post generation, scheduling, and analytics, targeting individuals and teams who want to maintain a consistent LinkedIn presence without manual writing. The service includes a CLI, integrations with Claude and other AI models, and a subscription model with free and Pro tiers.
image: https://www.innernote.space/opengraph-image.jpg?opengraph-image.0xcqmu47qk-v1.jpg
layout: provider
modified: '2026-11-12'
name: innernote
nav: Providers
network: true
overview: 'innernote is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Artificial Intelligence, LinkedIn, Content Generation, and Productivity.


  innernote''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: innernote Plans Pricing
  plan_count: 3
  slug: innernote-space-plans-pricing
random_paper: 27
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 19.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.08
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innernote-space/innernote-space-2026-12-08T220630.png
security:
- kind: domain-security
  name: innernote Domain Security
  slug: innernote-space-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: innernote-space
tags:
- Software-as-a-Service
- Artificial Intelligence
- LinkedIn
- Content Generation
- Productivity
website: https://innernote.space/
---
