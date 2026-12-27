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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: TryPitch Agentic Access
  operation_count: 8
  slug: trypitch-co-agentic-access
  summary_line: 8 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.trypitch.co
  baseurl_source: declared
  description: The Credits API from TryPitch — 1 operation(s) for credits.
  name: TryPitch Credits API
  slug: trypitch-co-credits-api
- baseURL: https://api.trypitch.co
  baseurl_source: declared
  description: The Pricing API from TryPitch — 1 operation(s) for pricing.
  name: TryPitch Pricing API
  slug: trypitch-co-pricing-api
- baseURL: https://api.trypitch.co
  baseurl_source: declared
  description: The Projects API from TryPitch — 4 operation(s) for projects.
  name: TryPitch Projects API
  slug: trypitch-co-projects-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/trypitch-co/capabilities/trypitch-co-capability-edges.yml
  title: TryPitch Business Capability Map
  type: CapabilityMap
  url: capabilities/trypitch-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trypitch-co/agentic-access/trypitch-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trypitch-co-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trypitch-co/plans/trypitch-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trypitch-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trypitch-co/rules/trypitch-co-rules.yml
  title: ''
  type: Spectral
  url: rules/trypitch-co-rules.yml
- group: design
  href: https://artifacts.apis.io/trypitch-co/json-ld/trypitch-co-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trypitch-co-context.jsonld
- group: design
  href: https://artifacts.apis.io/trypitch-co/vocabulary/trypitch-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trypitch-co-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/trypitch-co/data-model/trypitch-co-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trypitch-co-data-model.yml
- group: auth
  href: https://artifacts.apis.io/trypitch-co/authentication/trypitch-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trypitch-co-authentication.yml
- group: design
  href: https://artifacts.apis.io/trypitch-co/errors/trypitch-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trypitch-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trypitch-co/conformance/trypitch-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trypitch-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trypitch-co/llms/trypitch-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trypitch-co-llms.txt
- group: other
  href: https://artifacts.apis.io/trypitch-co/hosts/trypitch-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trypitch-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/trypitch-co/vendors/trypitch-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trypitch-co-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://trypitch.co/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/trypitch-co/security/trypitch-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trypitch-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trypitch.co/
- group: docs
  title: ''
  type: Documentation
  url: https://trypitch.co/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://trypitch.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://trypitch.co/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trypitch.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trypitch.co/terms
created: '2026-11-27'
description: TryPitch is an AI-powered production studio that creates launch videos, product demos, explainer videos, pitch decks, and edited footage from simple prompts, URLs, documents, or assets. It offers a suite of tools for marketers and product teams to generate cinematic content quickly, with customizable agents that research, script, and edit to deliver polished marketing assets.
image: https://trypitch.co/og-image.png?v=2
json_schemas:
- name: CreateProject
  property_count: 5
  slug: trypitch-co-create-project
- name: Project
  property_count: 14
  slug: trypitch-co-project
jsonld:
- class_count: 5
  name: Trypitch Co Context
  property_count: 24
  slug: trypitch-co-context
layout: provider
modified: '2026-11-27'
name: TryPitch
nav: Providers
network: true
overview: 'TryPitch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Credits API, Pricing API, and Projects API. Tagged areas include Artificial Intelligence, Video, Marketing, Automation, and Startups.


  The TryPitch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TryPitch''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 16 more developer resources.'
plans:
- name: TryPitch Plans Pricing
  plan_count: 5
  slug: trypitch-co-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: TryPitch API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: trypitch-co-rules
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.4
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 66.4
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 43.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TryPitch Authentication
  slug: trypitch-co-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TryPitch Domain Security
  slug: trypitch-co-domain-security
  summary_line: TLSv1.3 · HSTS
slug: trypitch-co
tags:
- Artificial Intelligence
- Video
- Marketing
- Automation
- Startups
website: https://trypitch.co/
---
