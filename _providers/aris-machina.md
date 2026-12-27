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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/aris-machina/security/aris-machina-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aris-machina-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.arismachina.com/
- group: start
  title: ''
  type: SignUp
  url: https://protos.arismachina.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.arismachina.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arismachina.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arismachina.com/policies/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.arismachina.com/trust
- group: auth
  title: ''
  type: Compliance
  url: https://www.arismachina.com/trust
- group: auth
  title: ''
  type: Security
  url: https://www.arismachina.com/trust
- group: auth
  href: https://artifacts.apis.io/aris-machina/security/aris-machina-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aris-machina-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/aris-machina/llms/aris-machina-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aris-machina-llms.txt
created: '2026-07-17'
description: Aris Machina builds AI-powered industrial software for advanced manufacturing, describing its mission as delivering "industrial superintelligence" that unifies design, production, and operations through AI agents and a shared semantic knowledge model. Its products include Protos, an AI co-engineer for R&D teams that accelerates design validation and simulation; Gemba, shopfloor operational agents that provide real-time equipment diagnostics; and the Ontology Toolkit, a knowledge-integration layer that bridges data across MES, ERP, and PLM systems. Aris Machina serves batteries, biopharma, robotics, defense, and aerospace, and is backed by Earlybird. The company operates from Stockholm, Bangalore, and California. This profile was surfaced as an Earlybird portfolio company and enriched from public web sources; Aris Machina does not currently publish a public developer API surface, OpenAPI specification, or SDKs.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/aris-machina.png
layout: provider
modified: '2026-07-18'
name: Aris Machina
nav: Providers
network: true
overview: 'Aris Machina is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Manufacturing, Industrial, and AI Agents.


  Aris Machina''s developer surface includes signup flow, engineering blog, and 9 more developer resources.'
random_paper: 37
score:
  band: minimal
  composite: 5.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 5.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aris-machina/aris-machina-2026-07-25T201149.png
security:
- kind: domain-security
  name: Aris Machina Domain Security
  slug: aris-machina-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Aris Machina Vulnerability Disclosure
  slug: aris-machina-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Aris Machina Trust Center
  slug: aris-machina-trust-center
  summary_line: GDPR, SOC 2 Type I
slug: aris-machina
tags:
- Company
- Artificial Intelligence
- Manufacturing
- Industrial
- AI Agents
- Simulation
- Knowledge Graph
- Ontology
website: https://www.arismachina.com/
---
