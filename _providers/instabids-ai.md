---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: InstaBids Agentic Access
  operation_count: 11
  slug: instabids-ai-agentic-access
  summary_line: 11 operations · 5 acting
api_count: 2
apis:
- baseURL: https://instabids.ai/api/agent
  baseurl_source: declared
  description: The Drafts API from InstaBids — 3 operation(s) for drafts.
  name: InstaBids Drafts API
  slug: instabids-ai-drafts-api
- baseURL: https://instabids-app-git-ib-bigbang-justins-projects-e2daa9e4.vercel.app/api/agent
  baseurl_source: declared
  description: The Jobs API from InstaBids — 4 operation(s) for jobs.
  name: InstaBids Jobs API
  slug: instabids-ai-jobs-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/instabids-ai/capabilities/instabids-ai-capability-edges.yml
  title: InstaBids Business Capability Map
  type: CapabilityMap
  url: capabilities/instabids-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/instabids-ai/agentic-access/instabids-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/instabids-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/instabids-ai/rules/instabids-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/instabids-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/instabids-ai/json-ld/instabids-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/instabids-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/instabids-ai/vocabulary/instabids-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/instabids-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/instabids-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/instabids-ai/data-model/instabids-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/instabids-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/instabids-ai/conventions/instabids-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/instabids-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/instabids-ai/conventions/instabids-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/instabids-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/instabids-ai/errors/instabids-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/instabids-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/instabids-ai/conformance/instabids-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/instabids-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/instabids-ai/llms/instabids-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instabids-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/instabids-ai/a2a/instabids-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/instabids-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/instabids-ai/well-known/instabids-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instabids-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/instabids-ai/hosts/instabids-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instabids-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/instabids-ai/vendors/instabids-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/instabids-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instabids.ai/terms
- group: start
  title: ''
  type: SignUp
  url: https://instabids.ai/pm/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instabids.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://instabids.ai/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://dev.instabids.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://instabids.ai/fl/guides
- group: auth
  href: https://artifacts.apis.io/instabids-ai/authentication/instabids-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/instabids-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/instabids-ai/security/instabids-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instabids-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instabids.ai/
created: '2026-11-12'
description: InstaBids is a platform that connects homeowners with contractors using AI to create clear job scopes without sharing phone numbers. Homeowners can post projects, receive bids from participating contractors, and choose whom to work with, while keeping contact details private until a contractor is selected. The service aims to reduce paid advertising costs and support small businesses across the United States.
image: https://instabids.ai/opengraph-image.png?opengraph-image.1j5znpk1mze3y.png
json_schemas:
- name: AgentBidList
  property_count: 2
  slug: instabids-ai-agent-bid-list
- name: AgentJobList
  property_count: 1
  slug: instabids-ai-agent-job-list
- name: AgentJobStatus
  property_count: 15
  slug: instabids-ai-agent-job-status
- name: AgentPreparedPublish
  property_count: 5
  slug: instabids-ai-agent-prepared-publish
jsonld:
- class_count: 6
  name: Instabids Ai Context
  property_count: 26
  slug: instabids-ai-context
layout: provider
modified: '2026-11-12'
name: InstaBids
nav: Providers
network: true
overview: 'InstaBids publishes 2 API contracts indexed on the [APIs.io](https://apis.io/) network: Drafts API and Jobs API. Tagged areas include Homeowners, Contractors, Artificial Intelligence, Bidding, and Construction.


  The InstaBids catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  InstaBids'' developer surface includes signup flow, pricing, documentation, API reference, authentication, and 20 more developer resources.'
plans:
- name: InstaBids Plans Pricing
  plan_count: 0
  slug: instabids-ai-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: InstaBids API Rules
  rule_count: 54
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 1
  slug: instabids-ai-rules
score:
  band: developing
  composite: 41.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.54
  coverage:
    artifact_dirs: 25
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 73.8
    developer_ergonomics: 29.7
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/instabids-ai/instabids-ai-2026-12-08T220800.png
security:
- kind: authentication
  name: InstaBids Authentication
  slug: instabids-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: InstaBids Domain Security
  slug: instabids-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: instabids-ai-create-anonymous-draft
  slug: instabids-ai-create-anonymous-draft
  url: https://artifacts.apis.io/instabids-ai/skills/instabids-ai-create-anonymous-draft.md
slug: instabids-ai
tags:
- Homeowners
- Contractors
- Artificial Intelligence
- Bidding
- Construction
website: https://instabids.ai/
---
