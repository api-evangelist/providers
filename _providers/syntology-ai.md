---
access_model:
  confidence: medium
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/syntology-ai/capabilities/syntology-ai-capability-edges.yml
  title: Syntology Business Capability Map
  type: CapabilityMap
  url: capabilities/syntology-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/syntology-ai/plans/syntology-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/syntology-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/syntology-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/syntology-ai/security/syntology-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/syntology-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/syntology-ai/authentication/syntology-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/syntology-ai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/syntology-ai/llms/syntology-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/syntology-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/syntology-ai/well-known/syntology-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/syntology-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/syntology-ai/well-known/syntology-ai-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/syntology-ai-app-security.txt
- group: agent
  href: https://artifacts.apis.io/syntology-ai/well-known/syntology-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/syntology-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/syntology-ai/hosts/syntology-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/syntology-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/syntology-ai/vendors/syntology-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/syntology-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/syntology-ai/security/syntology-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/syntology-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/syntology-ai/security/syntology-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/syntology-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://syntology.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://syntology.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://syntology.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://syntology.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://syntology.ai/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://syntology.ai/about
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are rendered as JavaScript shells without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://app.syntology.ai/docs/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Syntology provides a modern ontology for AI research, aggregating papers, code, citations, and authors into a structured, verifiable graph. The platform offers developers searchable access to millions of research artifacts, enabling traceable AI/ML development and reproducibility. It emphasizes transparency, attribution, and rigorous verification of sources, supporting both academic and commercial AI projects.
image: https://syntology.ai/og-image.png
json_schemas:
- name: PostApiOauthTrialTokenRequest
  property_count: 1
  slug: syntology-ai-post-api-oauth-trial-token-request
- name: PostMcpRequest
  property_count: 4
  slug: syntology-ai-post-mcp-request
- name: PostRegisterRequest
  property_count: 1
  slug: syntology-ai-post-register-request
jsonld:
- class_count: 3
  name: Syntology Ai Context
  property_count: 6
  slug: syntology-ai-context
layout: provider
modified: '2026-11-26'
name: Syntology
nav: Providers
network: true
overview: 'Syntology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Ontology, Research, Data, and Graph.


  The Syntology catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Syntology''s developer surface includes authentication, documentation, pricing, getting-started guide, and 15 more developer resources.'
plans:
- name: Syntology Plans Pricing
  plan_count: 2
  slug: syntology-ai-plans-pricing
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Syntology API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: syntology-ai-rules
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.74
      facet: regulatory
      mean: 15.1
      score: 26.7
      weight: 0.15
    base: 28.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.02
  coverage:
    artifact_dirs: 20
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 7.9
    developer_ergonomics: 38.8
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 30.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Syntology Authentication
  slug: syntology-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Syntology Domain Security
  slug: syntology-ai-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Syntology Vulnerability Disclosure
  slug: syntology-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: syntology-ai
tags:
- Artificial Intelligence
- Ontology
- Research
- Data
- Graph
website: https://syntology.ai/
---
