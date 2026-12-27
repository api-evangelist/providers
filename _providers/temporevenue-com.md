---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: TempoRevenue Agentic Access
  operation_count: 3
  slug: temporevenue-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://app.temporevenue.com/api/v1
  baseurl_source: declared
  description: Read publication credits.
  name: TempoRevenue Credits API
  slug: temporevenue-com-credits-api
- baseURL: https://app.temporevenue.com/api/v1
  baseurl_source: declared
  description: Create contract drafts and read their status. The endpoint names keep the word proposals for compatibility.
  name: TempoRevenue Proposals API
  slug: temporevenue-com-proposals-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/temporevenue-com/capabilities/temporevenue-com-capability-edges.yml
  title: TempoRevenue Business Capability Map
  type: CapabilityMap
  url: capabilities/temporevenue-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/temporevenue-com/agentic-access/temporevenue-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/temporevenue-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/temporevenue-com/plans/temporevenue-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/temporevenue-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/temporevenue-com/rules/temporevenue-com-rules.yml
  title: ''
  type: Spectral
  url: rules/temporevenue-com-rules.yml
- group: design
  href: https://artifacts.apis.io/temporevenue-com/json-ld/temporevenue-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/temporevenue-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/temporevenue-com/vocabulary/temporevenue-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/temporevenue-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/temporevenue-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/temporevenue-com/data-model/temporevenue-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/temporevenue-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/temporevenue-com/cli/temporevenue-com-cli.yml
  title: ''
  type: CLI
  url: cli/temporevenue-com-cli.yml
- group: design
  href: https://artifacts.apis.io/temporevenue-com/conventions/temporevenue-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/temporevenue-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/temporevenue-com/conventions/temporevenue-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/temporevenue-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/temporevenue-com/errors/temporevenue-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/temporevenue-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/temporevenue-com/conformance/temporevenue-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/temporevenue-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/temporevenue-com/llms/temporevenue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/temporevenue-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/temporevenue-com/well-known/temporevenue-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/temporevenue-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/temporevenue-com/hosts/temporevenue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/temporevenue-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/temporevenue-com/vendors/temporevenue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/temporevenue-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/temporevenue-com/authentication/temporevenue-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/temporevenue-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/temporevenue-com/security/temporevenue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temporevenue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://temporevenue.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://temporevenue.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://temporevenue.com/developers/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TempoRevenue/mcp
- group: start
  title: ''
  type: Login
  url: https://app.temporevenue.com/en/login
- group: commercial
  title: ''
  type: Pricing
  url: https://temporevenue.com/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.temporevenue.com/en/privacidade
- group: operate
  title: ''
  type: Support
  url: https://temporevenue.com/support/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.temporevenue.com/en/termos
created: '2026-11-26'
description: TempoRevenue provides an AI-powered contract generation platform that helps freelancers and agencies quickly create, price, and sign contracts. Users input client details and receive a ready-to-sign agreement with pricing, terms, and legal language. The service integrates with ChatGPT and Claude, offering multilingual support and a marketplace of contract templates. It aims to streamline the contracting workflow, reduce manual drafting time, and improve revenue predictability for service providers.
image: https://temporevenue.com/og-image-v4.jpg
json_schemas:
- name: CreateProposalRequest
  property_count: 3
  slug: temporevenue-com-create-proposal-request
- name: Credits
  property_count: 2
  slug: temporevenue-com-credits
- name: Proposal
  property_count: 6
  slug: temporevenue-com-proposal
- name: ProposalStatus
  property_count: 5
  slug: temporevenue-com-proposal-status
jsonld:
- class_count: 5
  name: Temporevenue Com Context
  property_count: 13
  slug: temporevenue-com-context
layout: provider
modified: '2026-11-26'
name: TempoRevenue
nav: Providers
network: true
overview: 'TempoRevenue publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Credits API and Proposals API. Tagged areas include Artificial Intelligence, Contract, Software-as-a-Service, Automation, and Freelancers.


  The TempoRevenue catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TempoRevenue''s developer surface includes CLI, authentication, documentation, pricing, support, and 23 more developer resources.'
plans:
- name: TempoRevenue Plans Pricing
  plan_count: 4
  slug: temporevenue-com-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: TempoRevenue API Rules
  rule_count: 69
  severity_counts:
    error: 67
    hint: 0
    info: 1
    warn: 1
  slug: temporevenue-com-rules
score:
  band: developing
  composite: 50.8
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
    base: 50.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.77
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 75.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 50.8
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
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TempoRevenue Authentication
  slug: temporevenue-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TempoRevenue Domain Security
  slug: temporevenue-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: create-proposal
  slug: temporevenue-com-create-proposal-skill
  url: https://artifacts.apis.io/temporevenue-com/skills/temporevenue-com-create-proposal-skill.md
slug: temporevenue-com
tags:
- Artificial Intelligence
- Contract
- Software-as-a-Service
- Automation
- Freelancers
website: https://temporevenue.com/
---
