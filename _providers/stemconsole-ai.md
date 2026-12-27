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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 10
  human_in_the_loop: 0
  name: StemConsole Agentic Access
  operation_count: 16
  slug: stemconsole-ai-agentic-access
  summary_line: 16 operations · 10 acting
api_count: 1
apis:
- baseURL: https://stemconsole.ai/api/v1
  baseurl_source: declared
  description: The Batches API from StemConsole — 1 operation(s) for batches.
  name: StemConsole Batches API
  slug: stemconsole-ai-batches-api
- baseURL: https://stemconsole.ai/api/v1
  baseurl_source: declared
  description: The Health API from StemConsole — 1 operation(s) for health.
  name: StemConsole Health API
  slug: stemconsole-ai-health-api
- baseURL: https://stemconsole.ai/api/v1
  baseurl_source: declared
  description: The Me API from StemConsole — 1 operation(s) for me.
  name: StemConsole Me API
  slug: stemconsole-ai-me-api
- baseURL: https://stemconsole.ai/api/v1
  baseurl_source: declared
  description: The Setlists API from StemConsole — 2 operation(s) for setlists.
  name: StemConsole Setlists API
  slug: stemconsole-ai-setlists-api
- baseURL: https://stemconsole.ai/api/v1
  baseurl_source: declared
  description: The Splits API from StemConsole — 3 operation(s) for splits.
  name: StemConsole Splits API
  slug: stemconsole-ai-splits-api
- baseURL: https://stemconsole.ai/api/v1
  baseurl_source: declared
  description: The Uploads API from StemConsole — 2 operation(s) for uploads.
  name: StemConsole Uploads API
  slug: stemconsole-ai-uploads-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/stemconsole-ai/agentic-access/stemconsole-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stemconsole-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stemconsole-ai/plans/stemconsole-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stemconsole-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stemconsole-ai/rules/stemconsole-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/stemconsole-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/stemconsole-ai/json-ld/stemconsole-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stemconsole-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/stemconsole-ai/vocabulary/stemconsole-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stemconsole-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stemconsole-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stemconsole-ai/data-model/stemconsole-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stemconsole-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/stemconsole-ai/conventions/stemconsole-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/stemconsole-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/stemconsole-ai/conventions/stemconsole-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/stemconsole-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/stemconsole-ai/errors/stemconsole-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stemconsole-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stemconsole-ai/conformance/stemconsole-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stemconsole-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stemconsole-ai/llms/stemconsole-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stemconsole-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/stemconsole-ai/a2a/stemconsole-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stemconsole-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/stemconsole-ai/well-known/stemconsole-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stemconsole-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/stemconsole-ai/hosts/stemconsole-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stemconsole-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/stemconsole-ai/vendors/stemconsole-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stemconsole-ai-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://stemconsole.ai/developers/
- group: auth
  href: https://artifacts.apis.io/stemconsole-ai/authentication/stemconsole-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stemconsole-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stemconsole-ai/security/stemconsole-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stemconsole-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stemconsole.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://stemconsole.ai/about/
- group: commercial
  title: ''
  type: Pricing
  url: https://stemconsole.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stemconsole.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stemconsole.ai/privacy/
- group: company
  title: ''
  type: Blog
  url: https://stemconsole.ai/blog/
created: '2026-11-26'
description: StemConsole provides a browser‑based AI stem splitter and practice room for musicians. Built by mixing engineer Dan Murtagh in Melbourne, it lets users isolate vocals, drums, bass, guitar, piano and other stems, offering free basic splits and a paid Pro tier with higher quality WAV downloads, more stems, and tempo/key tools. The service runs on dedicated GPU servers and does not use uploaded audio to train models.
image: https://stemconsole.ai/assets/og.png?v=2
json_schemas:
- name: ApiBatchReq
  property_count: 2
  slug: stemconsole-ai-api-batch-req
- name: ApiRenameReq
  property_count: 1
  slug: stemconsole-ai-api-rename-req
- name: ApiSetlistReq
  property_count: 2
  slug: stemconsole-ai-api-setlist-req
- name: ApiUploadDone
  property_count: 5
  slug: stemconsole-ai-api-upload-done
- name: ApiUploadReq
  property_count: 3
  slug: stemconsole-ai-api-upload-req
jsonld:
- class_count: 9
  name: Stemconsole Ai Context
  property_count: 18
  slug: stemconsole-ai-context
layout: provider
modified: '2026-11-26'
name: StemConsole
nav: Providers
network: true
overview: 'StemConsole publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Batches API, Health API, Me API, and 3 more. Tagged areas include Audio, Artificial Intelligence, Music, Stem Splitting, and Web App.


  The StemConsole catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  StemConsole''s developer surface includes API reference, authentication, documentation, pricing, engineering blog, and 20 more developer resources.'
plans:
- name: StemConsole Plans Pricing
  plan_count: 3
  slug: stemconsole-ai-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: StemConsole API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 2
  slug: stemconsole-ai-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 15.1
      score: 20.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.08
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 32.0
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: StemConsole Authentication
  slug: stemconsole-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: StemConsole Domain Security
  slug: stemconsole-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: stemconsole-ai-split-song
  slug: stemconsole-ai-split-song
  url: https://artifacts.apis.io/stemconsole-ai/skills/stemconsole-ai-split-song.md
slug: stemconsole-ai
tags:
- Audio
- Artificial Intelligence
- Music
- Stem Splitting
- Web App
website: https://stemconsole.ai/
---
