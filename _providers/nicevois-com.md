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
  band: agent-ready
  band_gated_from: agent-native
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: NiceVois Agentic Access
  operation_count: 17
  slug: nicevois-com-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 1
apis:
- baseURL: https://nicevois.com
  baseurl_source: declared
  description: Authenticated training eligibility, purchase entitlements and job requirements.
  name: NiceVois Account API
  slug: nicevois-com-account-api
- baseURL: https://nicevois.com
  baseurl_source: declared
  description: Authenticated private voice models and vocal conversion jobs.
  name: NiceVois Conversion API
  slug: nicevois-com-conversion-api
- baseURL: https://nicevois.com
  baseurl_source: declared
  description: Public service requirements and workflow.
  name: NiceVois Discovery API
  slug: nicevois-com-discovery-api
- baseURL: https://nicevois.com
  baseurl_source: declared
  description: Stem separation, lead and backing vocal splitting, noise removal and reverb removal on the customer's account. Each tool includes one free use of a file up to five minutes, never reset.
  name: NiceVois Free audio tools API
  slug: nicevois-com-free-audio-tools-api
- baseURL: https://nicevois.com
  baseurl_source: declared
  description: Authenticated private training jobs.
  name: NiceVois Training API
  slug: nicevois-com-training-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/nicevois-com/capabilities/nicevois-com-capability-edges.yml
  title: NiceVois Business Capability Map
  type: CapabilityMap
  url: capabilities/nicevois-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nicevois-com/agentic-access/nicevois-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nicevois-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nicevois-com/plans/nicevois-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nicevois-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nicevois-com/rules/nicevois-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nicevois-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nicevois-com/json-ld/nicevois-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nicevois-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nicevois-com/vocabulary/nicevois-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nicevois-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nicevois-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nicevois-com/data-model/nicevois-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nicevois-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nicevois-com/errors/nicevois-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nicevois-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nicevois-com/conformance/nicevois-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nicevois-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nicevois-com/llms/nicevois-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nicevois-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nicevois-com/mcp/nicevois-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nicevois-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nicevois-com/well-known/nicevois-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nicevois-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nicevois-com/hosts/nicevois-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nicevois-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nicevois-com/vendors/nicevois-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nicevois-com-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://nicevois.com/pricing
- group: auth
  href: https://artifacts.apis.io/nicevois-com/authentication/nicevois-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nicevois-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nicevois-com/security/nicevois-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nicevois-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nicevois.com/
- group: docs
  title: ''
  type: Documentation
  url: https://nicevois.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://nicevois.com/agent-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nicevois.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nicevois.com/privacy
created: '2026-11-19'
description: NiceVois provides an AI-powered voice workspace that enables users to train RVC voice models, convert vocals, generate songs, and split or clean audio stems. The platform offers a simple web interface with no installation required, allowing users to own their trained voice files and download them in various formats. It includes guides, privacy policies, and a range of vocal tools for creators and developers.
image: https://nicevois.com/nicevois-og.png
json_schemas:
- name: AudioJob
  property_count: 16
  slug: nicevois-com-audio-job
- name: ConversionCapabilities
  property_count: 14
  slug: nicevois-com-conversion-capabilities
- name: ConversionJob
  property_count: 16
  slug: nicevois-com-conversion-job
- name: CreateConversion
  property_count: 7
  slug: nicevois-com-create-conversion
- name: CreateTrainingJob
  property_count: 9
  slug: nicevois-com-create-training-job
- name: TrainingJob
  property_count: 20
  slug: nicevois-com-training-job
jsonld:
- class_count: 25
  name: Nicevois Com Context
  property_count: 129
  slug: nicevois-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at nicevois.com.
  name: NiceVois MCP Server
  slug: nicevois-com-mcp-yml
modified: '2026-11-19'
name: NiceVois
nav: Providers
network: true
overview: 'NiceVois publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Conversion API, Discovery API, and 2 more. Tagged areas include Artificial Intelligence, Voice, Audio, Machine Learning, and Software-as-a-Service.


  The NiceVois catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NiceVois'' developer surface includes pricing, authentication, documentation, API reference, and 19 more developer resources.'
plans:
- name: NiceVois Plans Pricing
  plan_count: 6
  slug: nicevois-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: NiceVois API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 5
    warn: 5
  slug: nicevois-com-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.89
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 71.2
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: NiceVois Authentication
  slug: nicevois-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NiceVois Domain Security
  slug: nicevois-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 4
skills:
- name: nicevois-com-check-and-quote-training
  slug: nicevois-com-check-and-quote-training
  url: https://artifacts.apis.io/nicevois-com/skills/nicevois-com-check-and-quote-training.md
- name: nicevois-com-run-free-audio-tool
  slug: nicevois-com-run-free-audio-tool
  url: https://artifacts.apis.io/nicevois-com/skills/nicevois-com-run-free-audio-tool.md
- name: nicevois-com-train-model
  slug: nicevois-com-train-model
  url: https://artifacts.apis.io/nicevois-com/skills/nicevois-com-train-model.md
- name: nicevois-com-voice-conversion
  slug: nicevois-com-voice-conversion
  url: https://artifacts.apis.io/nicevois-com/skills/nicevois-com-voice-conversion.md
slug: nicevois-com
tags:
- Artificial Intelligence
- Voice
- Audio
- Machine Learning
- Software-as-a-Service
website: https://nicevois.com/
---
