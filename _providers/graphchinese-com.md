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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented at GraphChinese guides page, but no machine-readable contract found.
  name: GraphChinese API
  slug: graphchinese-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/graphchinese-com/plans/graphchinese-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/graphchinese-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/graphchinese-com/llms/graphchinese-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/graphchinese-com-llms.txt
- group: other
  href: https://artifacts.apis.io/graphchinese-com/hosts/graphchinese-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/graphchinese-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/graphchinese-com/vendors/graphchinese-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/graphchinese-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://graphchinese.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://graphchinese.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://graphchinese.com/guides
- group: auth
  href: https://artifacts.apis.io/graphchinese-com/security/graphchinese-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/graphchinese-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://graphchinese.com/
coverage:
  checked: '2026-11-10'
  detail: Documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts.
  evidence:
  - status: 200
    url: https://graphchinese.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: GraphChinese offers a mastery‑based Mandarin learning platform built on a knowledge graph. Users can study from zero through the HSK 6 syllabus, with lessons organized by tones, characters, and spaced‑repetition. A one‑time $49 fee provides lifetime access, a demo study room, and a free placement test. The service integrates with ChatGPT plugins and emphasizes self‑paced, comprehensive language acquisition.
image: https://graphchinese.com/assets/og-graph.png?v=2
layout: provider
modified: '2026-11-10'
name: GraphChinese
nav: Providers
network: true
overview: 'GraphChinese is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Self‑study and HSK.


  GraphChinese''s developer surface includes documentation and 8 more developer resources.'
plans:
- name: GraphChinese Plans Pricing
  plan_count: 1
  slug: graphchinese-com-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.38
  coverage:
    artifact_dirs: 9
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/graphchinese-com/graphchinese-com-2026-12-08T213129.png
security:
- kind: domain-security
  name: GraphChinese Domain Security
  slug: graphchinese-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: graphchinese-com
tags:
- Self‑study
- HSK
website: https://graphchinese.com/
---
