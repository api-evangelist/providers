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
- group: agent
  href: https://artifacts.apis.io/artificial-agency/llms/artificial-agency-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/artificial-agency-llms.txt
- group: other
  href: https://artifacts.apis.io/artificial-agency/hosts/artificial-agency-hosts.yml
  title: ''
  type: Hosts
  url: hosts/artificial-agency-hosts.yml
- group: other
  href: https://artifacts.apis.io/artificial-agency/vendors/artificial-agency-vendors.yml
  title: ''
  type: Vendors
  url: vendors/artificial-agency-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.artificial.agency/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.artificial.agency/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.artificial.agency/news
- group: company
  title: ''
  type: Blog
  url: https://www.artificial.agency/news/category/Blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.artificial.agency/
- group: auth
  href: https://artifacts.apis.io/artificial-agency/security/artificial-agency-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/artificial-agency-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.artificial.agency
- group: other
  href: https://artifacts.apis.io/artificial-agency/privacy/artificial-agency-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/artificial-agency-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: The main site returns only a JavaScript shell and no machine‑readable spec could be found.
  evidence:
  - status: 200
    url: https://www.artificial.agency
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-29'
description: Artificial Agency builds a generative behavior engine that enables game developers to create AI-driven characters and systems. Their platform transforms game systems into intelligent agents using foundation models, offering APIs, SDKs, and tools for studios of any size to integrate autonomous behavior into games.
image: http://static1.squarespace.com/static/65e731e6770ff90feed822dd/t/669601dc9cd5174e4d7efb37/1721106908871/aa-video-placeholder.png?format=1500w
layout: provider
modified: '2026-10-29'
name: Artificial Agency
nav: Providers
network: true
overview: 'Artificial Agency is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Behavior Engine, Game Development, AI NPCs, Generative AI, and Unity Support.


  Artificial Agency''s developer surface includes support, engineering blog, documentation, and 8 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 17.9
      score: 7.6
      weight: 0.15
    base: 9.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.13
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 8.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 7.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/artificial-agency/artificial-agency-2026-11-03T121137.png
security:
- kind: domain-security
  name: Artificial Agency Domain Security
  slug: artificial-agency-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: artificial-agency
tags:
- Behavior Engine
- Game Development
- AI NPCs
- Generative AI
- Unity Support
- Studio Tools
website: https://www.artificial.agency
---
