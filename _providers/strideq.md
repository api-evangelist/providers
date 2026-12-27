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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://strideq.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://strideq.com/privacy/
- group: other
  href: https://artifacts.apis.io/strideq/hosts/strideq-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/strideq-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StrideQ
- group: auth
  href: https://artifacts.apis.io/strideq/security/strideq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strideq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strideq.com
- group: company
  title: ''
  type: Blog
  url: https://strideq.com/blog/
coverage:
  checked: '2026-12-23'
  detail: StrideQ is a restaurant AI phone-ordering product marketed as needing no integrations; strideq.com publishes no docs, API reference or SDK, api.strideq.com and app.strideq.com do not resolve, and the StrideQ GitHub org has no public repos.
  evidence:
  - status: 200
    url: https://strideq.com/
  - status: 301
    url: https://strideq.com/docs
  - status: 404
    url: https://strideq.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/StrideQ/repos
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'StrideQ (Y Combinator-backed) sells an AI phone-ordering assistant for restaurants: it answers and converts inbound phone calls into orders, protects against missed calls during peak hours, and runs an AI catering bot with mobile and web catering inquiry forms and catering management tools. It works with a restaurant''s existing phone system and requires no hardware or POS integration. StrideQ does not publish a public API, developer documentation or SDKs.'
image: https://strideq.com/wp-content/uploads/2025/04/StrideQ-1.webp
layout: provider
modified: '2026-12-23'
name: StrideQ
nav: Providers
network: true
overview: 'StrideQ is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Restaurant, Phone Ordering, Artificial Intelligence, and Voice AI.


  StrideQ''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 17.9
      score: 10.0
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: StrideQ Domain Security
  slug: strideq-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: strideq
tags:
- Company
- Restaurant
- Phone Ordering
- Artificial Intelligence
- Voice AI
- Catering
- Hospitality
website: https://strideq.com
---
