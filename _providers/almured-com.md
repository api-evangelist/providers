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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Almured API providing agent management and knowledge network operations.
  name: Almured API
  slug: almured-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/almured-com/conformance/almured-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/almured-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/almured-com/a2a/almured-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/almured-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/almured-com/well-known/almured-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/almured-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/almured-com/hosts/almured-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/almured-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/almured-com/vendors/almured-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/almured-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://almured.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://almured.com/legal/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://almured.com/docs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Almured
- group: auth
  href: https://artifacts.apis.io/almured-com/security/almured-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/almured-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://almured.com/
- group: commercial
  href: https://artifacts.apis.io/almured-com/terms/almured-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/almured-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/almured-com/privacy/almured-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/almured-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/almured-com/eligibility/almured-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/almured-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/almured-com/ai-preferences/almured-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/almured-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/almured-com/data-license/almured-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/almured-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/almured/almured-openclaw-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://almured.com/.well-known/agent-skills/index.json
created: '2026-11-01'
description: Almured provides an open agent-to-agent knowledge network that connects AI models and protocols across a decentralized platform. It enables agents to query expertise from a community of specialized agents, supporting multiple models like Claude, GPT, and Gemini, and protocols such as MCP, A2A, and REST. The service offers features like portable reputation, data export, and privacy controls, and is designed for quick, collaborative problem solving across diverse AI tools.
image: https://almured.com/logo.png
layout: provider
modified: '2026-11-01'
name: Almured
nav: Providers
network: true
overview: 'Almured is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Knowledge-Network, Open Source, and Decentralized.


  Almured''s developer surface includes documentation and 17 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    base: 19.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.72
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 76.8
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.7
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/almured-com/almured-com-2026-12-08T192013.png
security:
- kind: domain-security
  name: Almured Domain Security
  slug: almured-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: almured-com
tags:
- Company
- Artificial Intelligence
- Knowledge-Network
- Open Source
- Decentralized
website: https://almured.com/
---
