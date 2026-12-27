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
    agent_card: conformant
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'LatchBio API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-10-22); not the provider''s own document.'
  name: LatchBio API
  slug: latchbio-api
artifact_total: 4
common:
- group: start
  title: ''
  type: SignUp
  url: https://console.latch.bio/signup
- group: design
  href: https://artifacts.apis.io/latchbio/rules/latchbio-rules.yml
  title: ''
  type: Spectral
  url: rules/latchbio-rules.yml
- group: design
  href: https://artifacts.apis.io/latchbio/vocabulary/latchbio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/latchbio-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/latchbio/cli/latchbio-cli.yml
  title: ''
  type: CLI
  url: cli/latchbio-cli.yml
- group: design
  href: https://artifacts.apis.io/latchbio/conformance/latchbio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/latchbio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/latchbio/llms/latchbio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/latchbio-llms.txt
- group: other
  href: https://artifacts.apis.io/latchbio/a2a/latchbio-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/latchbio-a2a.yml
- group: agent
  href: https://artifacts.apis.io/latchbio/mcp/latchbio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/latchbio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/latchbio/well-known/latchbio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/latchbio-well-known.yml
- group: other
  href: https://artifacts.apis.io/latchbio/hosts/latchbio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/latchbio-hosts.yml
- group: other
  href: https://artifacts.apis.io/latchbio/vendors/latchbio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/latchbio-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://latch.bio/security
- group: company
  title: ''
  type: Blog
  url: https://blog.latch.bio/
- group: start
  title: ''
  type: GettingStarted
  url: https://wiki.latch.bio/start/quickstart
- group: auth
  href: https://artifacts.apis.io/latchbio/security/latchbio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/latchbio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://latch.bio/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.latch.bio/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.latch.bio/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wiki.latch.bio/wiki/resources/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wiki.latch.bio/wiki/resources/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/latchbio/terms/latchbio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/latchbio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/latchbio/privacy/latchbio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/latchbio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/latchbio/eligibility/latchbio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/latchbio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/latchbio/ai-preferences/latchbio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/latchbio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/latchbio/data-license/latchbio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/latchbio-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://wiki.latch.bio/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://wiki.latch.bio/.well-known/skills/index.json
created: '2026-10-22'
description: LatchBio provides a platform that harmonizes wet and dry lab workflows, enabling high‑throughput biological experiments, data capture, and analysis. By integrating laboratory automation, assay management, and machine‑learning driven insights, LatchBio helps researchers accelerate discovery and improve reproducibility across biotech and pharmaceutical research.
image: https://latch.bio/_next/static/media/open_graph.0fb8911c.png
layout: provider
mcp_servers:
- description: Remote MCP server at wiki.latch.bio.
  name: LatchBio MCP Server
  slug: latchbio-mcp-yml
modified: '2026-10-22'
name: LatchBio
nav: Providers
network: true
overview: 'LatchBio is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Lab Automation, Data Analytics, Machine Learning, and Platform.


  The LatchBio catalog on APIs.io includes 1 Spectral governance ruleset.


  LatchBio''s developer surface includes signup flow, CLI, engineering blog, getting-started guide, documentation, API reference, and 21 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: LatchBio API Rules
  rule_count: 18
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 1
  slug: latchbio-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 27.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.64
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 37.7
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/latchbio/latchbio-2026-11-03T134700.png
security:
- kind: domain-security
  name: LatchBio Domain Security
  slug: latchbio-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: latchbio
tags:
- Biotechnology
- Lab Automation
- Data Analytics
- Machine Learning
- Platform
- Company
website: https://latch.bio/
---
