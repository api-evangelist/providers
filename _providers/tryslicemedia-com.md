---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Slice Agentic Access
  operation_count: 36
  slug: tryslicemedia-com-agentic-access
  summary_line: 36 operations · 22 acting
api_count: 1
apis:
- baseURL: https://tryslicemedia.com/api/v1
  baseurl_source: declared
  description: The Account API from Slice — 1 operation(s) for account.
  name: Slice Account API
  slug: tryslicemedia-com-account-api
- baseURL: https://tryslicemedia.com/api/v1
  baseurl_source: declared
  description: The Clips API from Slice — 6 operation(s) for clips.
  name: Slice Clips API
  slug: tryslicemedia-com-clips-api
- baseURL: https://tryslicemedia.com/api/v1
  baseurl_source: declared
  description: The Episodes API from Slice — 3 operation(s) for episodes.
  name: Slice Episodes API
  slug: tryslicemedia-com-episodes-api
- baseURL: https://tryslicemedia.com/api/v1
  baseurl_source: declared
  description: The Jobs API from Slice — 1 operation(s) for jobs.
  name: Slice Jobs API
  slug: tryslicemedia-com-jobs-api
- baseURL: https://tryslicemedia.com/api/v1
  baseurl_source: declared
  description: The Tools API from Slice — 18 operation(s) for tools.
  name: Slice Tools API
  slug: tryslicemedia-com-tools-api
- baseURL: https://tryslicemedia.com/api/v1
  baseurl_source: declared
  description: The Transcripts API from Slice — 2 operation(s) for transcripts.
  name: Slice Transcripts API
  slug: tryslicemedia-com-transcripts-api
- baseURL: https://tryslicemedia.com/api/v1
  baseurl_source: declared
  description: The Webhooks API from Slice — 3 operation(s) for webhooks.
  name: Slice Webhooks API
  slug: tryslicemedia-com-webhooks-api
artifact_total: 24
asyncapis:
- description: ''
  name: Tryslicemedia Com Webhooks
  slug: tryslicemedia-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/tryslicemedia-com/capabilities/tryslicemedia-com-capability-edges.yml
  title: Slice Business Capability Map
  type: CapabilityMap
  url: capabilities/tryslicemedia-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/tryslicemedia-com/agentic-access/tryslicemedia-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tryslicemedia-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tryslicemedia-com/plans/tryslicemedia-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tryslicemedia-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tryslicemedia-com/rules/tryslicemedia-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tryslicemedia-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tryslicemedia-com/json-ld/tryslicemedia-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tryslicemedia-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tryslicemedia-com/vocabulary/tryslicemedia-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tryslicemedia-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tryslicemedia-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tryslicemedia-com/asyncapi/tryslicemedia-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tryslicemedia-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/tryslicemedia-com/data-model/tryslicemedia-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tryslicemedia-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tryslicemedia-com/conventions/tryslicemedia-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tryslicemedia-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tryslicemedia-com/conventions/tryslicemedia-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tryslicemedia-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tryslicemedia-com/errors/tryslicemedia-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tryslicemedia-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tryslicemedia-com/conformance/tryslicemedia-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tryslicemedia-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tryslicemedia-com/llms/tryslicemedia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tryslicemedia-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/tryslicemedia-com/well-known/tryslicemedia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tryslicemedia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tryslicemedia-com/hosts/tryslicemedia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tryslicemedia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tryslicemedia-com/vendors/tryslicemedia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tryslicemedia-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tryslicemedia.com/terms
- group: operate
  title: ''
  type: Support
  url: https://tryslicemedia.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tryslicemedia.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://tryslicemedia.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://tryslicemedia.com/podcast-covers/news
- group: docs
  title: ''
  type: Documentation
  url: https://tryslicemedia.com/shorts/guides
- group: company
  title: ''
  type: Blog
  url: https://tryslicemedia.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://tryslicemedia.com/developers
- group: auth
  href: https://artifacts.apis.io/tryslicemedia-com/authentication/tryslicemedia-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tryslicemedia-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/tryslicemedia-com/security/tryslicemedia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tryslicemedia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryslicemedia.com/
created: '2026-11-27'
description: Slice provides a suite of tools for podcasters, creators, and coaches, enabling them to transform long audio or video content into short, captioned clips, generate transcripts, create cover art, and automate various post‑production tasks. Their platform offers free utilities, premium services, and data insights, aiming to streamline the workflow for solo creators and small teams.
image: https://tryslicemedia.com/slice-creatives-og.png
json_schemas:
- name: EpisodeCreated
  property_count: 7
  slug: tryslicemedia-com-episode-created
- name: FoundClip
  property_count: 16
  slug: tryslicemedia-com-found-clip
- name: Job
  property_count: 11
  slug: tryslicemedia-com-job
- name: MakeClips
  property_count: 4
  slug: tryslicemedia-com-make-clips
- name: Me
  property_count: 5
  slug: tryslicemedia-com-me
- name: Transcript
  property_count: 11
  slug: tryslicemedia-com-transcript
jsonld:
- class_count: 13
  name: Tryslicemedia Com Context
  property_count: 55
  slug: tryslicemedia-com-context
layout: provider
modified: '2026-11-27'
name: Slice
nav: Providers
network: true
overview: 'Slice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Clips API, Episodes API, and 4 more. Tagged areas include Podcasts, Media Tools, Content Creation, and Software-as-a-Service.


  The Slice catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Slice''s developer surface includes support, pricing, documentation, engineering blog, API reference, authentication, and 22 more developer resources.'
plans:
- name: Slice Plans Pricing
  plan_count: 3
  slug: tryslicemedia-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Slice API Rules
  rule_count: 56
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 5
  slug: tryslicemedia-com-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.61
  coverage:
    artifact_dirs: 26
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 36.6
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Slice Authentication
  slug: tryslicemedia-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Slice Domain Security
  slug: tryslicemedia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: tryslicemedia-com-episode-workflow
  slug: tryslicemedia-com-episode-workflow
  url: https://artifacts.apis.io/tryslicemedia-com/skills/tryslicemedia-com-episode-workflow.md
- name: tryslicemedia-com-make-clips-workflow
  slug: tryslicemedia-com-make-clips-workflow
  url: https://artifacts.apis.io/tryslicemedia-com/skills/tryslicemedia-com-make-clips-workflow.md
- name: tryslicemedia-com-manage-webhooks
  slug: tryslicemedia-com-manage-webhooks
  url: https://artifacts.apis.io/tryslicemedia-com/skills/tryslicemedia-com-manage-webhooks.md
- name: tryslicemedia-com-transcripts-create-and-retrieve
  slug: tryslicemedia-com-transcripts-create-and-retrieve
  url: https://artifacts.apis.io/tryslicemedia-com/skills/tryslicemedia-com-transcripts-create-and-retrieve.md
slug: tryslicemedia-com
tags:
- Podcasts
- Media Tools
- Content Creation
- Software-as-a-Service
website: https://tryslicemedia.com/
---
