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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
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
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to Jellypod podcasts, episodes, hosts, sources, and voices.
  name: Jellypod API
  slug: api
- baseURL: https://api.jellypod.com
  baseurl_source: declared
  description: Programmatic access to Jellypod podcasts, episodes, hosts, sources, and voices.
  name: Jellypod API API
  slug: jellypod-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/jellypod-com/rules/jellypod-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jellypod-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jellypod-com/json-ld/jellypod-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jellypod-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jellypod-com/vocabulary/jellypod-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jellypod-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jellypod-com/conventions/jellypod-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/jellypod-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/jellypod-com/conventions/jellypod-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jellypod-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/jellypod-com/conformance/jellypod-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jellypod-com-conformance.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jellypod.com/terms
- group: commercial
  href: https://artifacts.apis.io/jellypod-com/plans/jellypod-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jellypod-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/jellypod-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/jellypod-com/data-model/jellypod-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jellypod-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/jellypod-com/errors/jellypod-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jellypod-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/jellypod-com/llms/jellypod-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jellypod-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/jellypod-com/well-known/jellypod-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jellypod-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jellypod-com/hosts/jellypod-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jellypod-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jellypod-com/vendors/jellypod-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jellypod-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.jellypod.com/getting-started/what-is-jellypod
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.jellypod.com</code
- group: auth
  href: https://artifacts.apis.io/jellypod-com/security/jellypod-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jellypod-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jellypod.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.jellypod.com
- group: docs
  title: ''
  type: APIReference
  url: https://api.jellypod.com
- group: company
  title: ''
  type: Blog
  url: https://www.jellypod.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.jellypod.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jellypod.com/privacy-policy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://jellypod.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.jellypod.com/.well-known/agent-skills/index.json
created: '2026-11-12'
description: Jellypod, Inc. provides an AI-powered platform that transforms ideas, documents, scripts, and slides into fully produced podcasts, videos, short clips, and voiceovers. Supporting over 121 languages and 3,300+ AI voices, the service offers tools for creating stick‑man animations, micro‑dramas, and automated publishing workflows. It serves creators, educators, and enterprises, offering free tools for educators and paid plans for businesses.
image: https://www.jellypod.com/api/og?title=Jellypod%3A+AI+Video+and+Podcast+Generator
json_schemas:
- name: CreatePodcastInput
  property_count: 9
  slug: jellypod-com-create-podcast-input
- name: EpisodeDetail
  property_count: 18
  slug: jellypod-com-episode-detail
- name: GenerateEpisodeInput
  property_count: 9
  slug: jellypod-com-generate-episode-input
- name: Insights
  property_count: 10
  slug: jellypod-com-insights
- name: PodcastAnalytics
  property_count: 7
  slug: jellypod-com-podcast-analytics
- name: UpdatePodcastInput
  property_count: 9
  slug: jellypod-com-update-podcast-input
jsonld:
- class_count: 38
  name: Jellypod Com Context
  property_count: 93
  slug: jellypod-com-context
layout: provider
modified: '2026-11-12'
name: Jellypod, Inc.
nav: Providers
network: true
overview: 'Jellypod, Inc. publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Jellypod API API, and 1 more. Tagged areas include Podcast creation, Content Automation, and Enterprise content platform.


  The Jellypod, Inc. catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Jellypod, Inc.''s developer surface includes getting-started guide, documentation, API reference, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: Jellypod, Inc. Plans Pricing
  plan_count: 6
  slug: jellypod-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Jellypod, Inc. API Rules
  rule_count: 69
  severity_counts:
    error: 50
    hint: 0
    info: 4
    warn: 15
  slug: jellypod-com-rules
score:
  band: developing
  composite: 44.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.0
  coverage:
    artifact_dirs: 22
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 41.2
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.0
  provenance:
    conformance: derived
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/jellypod-com/jellypod-com-2026-12-08T221706.png
security:
- kind: domain-security
  name: Jellypod, Inc. Domain Security
  slug: jellypod-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jellypod-com
tags:
- Podcast creation
- Content Automation
- Enterprise content platform
website: https://jellypod.com/
---
