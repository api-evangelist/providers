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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 1
  name: Nullcone Agentic Access
  operation_count: 19
  slug: nullcone-ai-agentic-access
  summary_line: 19 operations · 8 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Agent API from Nullcone — 3 operation(s) for agent.
  name: Nullcone Agent API
  slug: nullcone-ai-agent-api
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Detection API from Nullcone — 1 operation(s) for detection.
  name: Nullcone Detection API
  slug: nullcone-ai-detection-api
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Feed API from Nullcone — 1 operation(s) for feed.
  name: Nullcone Feed API
  slug: nullcone-ai-feed-api
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Health API from Nullcone — 1 operation(s) for health.
  name: Nullcone Health API
  slug: nullcone-ai-health-api
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Ioc API from Nullcone — 3 operation(s) for ioc.
  name: Nullcone Ioc API
  slug: nullcone-ai-ioc-api
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Leaderboard API from Nullcone — 1 operation(s) for leaderboard.
  name: Nullcone Leaderboard API
  slug: nullcone-ai-leaderboard-api
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Scan API from Nullcone — 1 operation(s) for scan.
  name: Nullcone Scan API
  slug: nullcone-ai-scan-api
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Session API from Nullcone — 2 operation(s) for session.
  name: Nullcone Session API
  slug: nullcone-ai-session-api
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Stats API from Nullcone — 1 operation(s) for stats.
  name: Nullcone Stats API
  slug: nullcone-ai-stats-api
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Threats API from Nullcone — 3 operation(s) for threats.
  name: Nullcone Threats API
  slug: nullcone-ai-threats-api
- baseURL: https://nullcone.ai/api
  baseurl_source: declared
  description: The Vote API from Nullcone — 1 operation(s) for vote.
  name: Nullcone Vote API
  slug: nullcone-ai-vote-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/nullcone-ai/capabilities/nullcone-ai-capability-edges.yml
  title: Nullcone Business Capability Map
  type: CapabilityMap
  url: capabilities/nullcone-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nullcone-ai/agentic-access/nullcone-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nullcone-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/nullcone-ai/rules/nullcone-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/nullcone-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/nullcone-ai/json-ld/nullcone-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nullcone-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/nullcone-ai/vocabulary/nullcone-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nullcone-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nullcone-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nullcone-ai/data-model/nullcone-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nullcone-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/nullcone-ai/errors/nullcone-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nullcone-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nullcone-ai/conformance/nullcone-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nullcone-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/nullcone-ai/hosts/nullcone-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nullcone-ai-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nullcone-ai/security/nullcone-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nullcone-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nullcone.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://nullcone.ai/api/docs
- group: docs
  title: ''
  type: APIReference
  url: https://nullcone.ai/api/redoc
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/maco144/nullcone-security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nullcone.ai/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nullcone.ai/terms.html
created: '2026-11-20'
description: Nullcone provides free threat intelligence for developers and AI agents, blocking malicious IPs, domains, prompt injections, and AI skill attacks. Offering over 2 million threat signatures, it can be installed via a single pip command or one‑line install, delivering real‑time protection for code and LLM prompts. The service is free forever, with open‑source tooling and a simple API for integration.
image: https://nullcone.ai/og.png
json_schemas:
- name: AgentRegisterRequest
  property_count: 5
  slug: nullcone-ai-agent-register-request
- name: DetectionReport
  property_count: 3
  slug: nullcone-ai-detection-report
- name: FPVote
  property_count: 2
  slug: nullcone-ai-fpvote
- name: IOCSubmit
  property_count: 8
  slug: nullcone-ai-iocsubmit
- name: SessionCreateResponse
  property_count: 3
  slug: nullcone-ai-session-create-response
- name: SkillScanRequest
  property_count: 2
  slug: nullcone-ai-skill-scan-request
jsonld:
- class_count: 11
  name: Nullcone Ai Context
  property_count: 32
  slug: nullcone-ai-context
layout: provider
modified: '2026-11-20'
name: Nullcone
nav: Providers
network: true
overview: 'Nullcone publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Agent API, Detection API, Feed API, and 8 more. Tagged areas include Security, Threat Intelligence, Artificial Intelligence, Developers, and Open Source.


  The Nullcone catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nullcone''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Nullcone API Rules
  rule_count: 41
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 1
  slug: nullcone-ai-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.4
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.2
    catalog_earned_first_party: 0.0
    catalog_gap: 55.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 18.0
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 30.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Nullcone Domain Security
  slug: nullcone-ai-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: nullcone-ai-register-and-submit-ioc
  slug: nullcone-ai-register-and-submit-ioc
  url: https://artifacts.apis.io/nullcone-ai/skills/nullcone-ai-register-and-submit-ioc.md
slug: nullcone-ai
tags:
- Security
- Threat Intelligence
- Artificial Intelligence
- Developers
- Open Source
website: https://nullcone.ai/
---
