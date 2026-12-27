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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 4
  name: Qumulusai Agentic Access
  operation_count: 15
  slug: qumulusai-agentic-access
  summary_line: 15 operations · 7 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.qumulusai.com
  baseurl_source: declared
  description: The jobs API from Qumulusai, for jobs.
  name: Qumulusai Jobs API
  slug: qumulusai-jobs-api
- baseURL: https://api.qumulusai.com
  baseurl_source: declared
  description: The servers API from Qumulusai, for servers.
  name: Qumulusai Servers API
  slug: qumulusai-servers-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/qumulusai/agentic-access/qumulusai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/qumulusai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/qumulusai/rules/qumulusai-rules.yml
  title: ''
  type: Spectral
  url: rules/qumulusai-rules.yml
- group: design
  href: https://artifacts.apis.io/qumulusai/json-ld/qumulusai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qumulusai-context.jsonld
- group: design
  href: https://artifacts.apis.io/qumulusai/vocabulary/qumulusai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qumulusai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/qumulusai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/qumulusai/data-model/qumulusai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qumulusai-data-model.yml
- group: design
  href: https://artifacts.apis.io/qumulusai/conventions/qumulusai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/qumulusai-conventions.yml
- group: design
  href: https://artifacts.apis.io/qumulusai/conventions/qumulusai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/qumulusai-conventions.yml
- group: design
  href: https://artifacts.apis.io/qumulusai/errors/qumulusai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/qumulusai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/qumulusai/conformance/qumulusai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qumulusai-conformance.yml
- group: other
  href: https://artifacts.apis.io/qumulusai/hosts/qumulusai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qumulusai-hosts.yml
- group: other
  href: https://artifacts.apis.io/qumulusai/vendors/qumulusai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qumulusai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.qumulusai.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.qumulusai.com/privacy-policy
- group: docs
  title: ''
  type: APIReference
  url: https://api.qumulusai.com/docs/
- group: auth
  href: https://artifacts.apis.io/qumulusai/authentication/qumulusai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/qumulusai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/qumulusai/security/qumulusai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qumulusai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.qumulusai.com
created: '2026-12-14'
description: QumulusAI designs and deploys single-tenant GPU environments with committed capacity, offering customer‑controlled workloads and infrastructure accountability from design through operation. Their AI Cloud platform provides dedicated GPU and CPU compute, secure storage, private networking, and managed Kubernetes, targeting enterprises, research labs, and AI startups. The company emphasizes secure AI, lifecycle management, and production‑grade services for AI workloads.
image: http://static1.squarespace.com/static/67bdecf37c020657950f6723/t/691e1178c1c8497b6ac0043d/1763578232990/SocialImage.jpg?format=1500w
json_schemas:
- name: Job
  property_count: 19
  slug: qumulusai-job
- name: ServerPowerActionResponse
  property_count: 4
  slug: qumulusai-server-power-action-response
- name: ServerPowerStatus
  property_count: 5
  slug: qumulusai-server-power-status
- name: ServerRebootResponse
  property_count: 4
  slug: qumulusai-server-reboot-response
- name: Server
  property_count: 15
  slug: qumulusai-server
- name: ServersListResponse
  property_count: 4
  slug: qumulusai-servers-list-response
jsonld:
- class_count: 26
  name: Qumulusai Context
  property_count: 79
  slug: qumulusai-context
layout: provider
modified: '2026-12-14'
name: Qumulusai
nav: Providers
network: true
overview: 'Qumulusai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Jobs API and Servers API. Tagged areas include Company, Artificial Intelligence, Cloud, GPU, and Infrastructure.


  The Qumulusai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Qumulusai''s developer surface includes API reference, authentication, and 16 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Qumulusai API Rules
  rule_count: 62
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 6
  slug: qumulusai-rules
score:
  band: thin
  composite: 35.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.29
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.8
    developer_ergonomics: 20.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.3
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
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Qumulusai Authentication
  slug: qumulusai-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Qumulusai Domain Security
  slug: qumulusai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: qumulusai-power-cycle-server
  slug: qumulusai-power-cycle-server
  url: https://artifacts.apis.io/qumulusai/skills/qumulusai-power-cycle-server.md
slug: qumulusai
tags:
- Company
- Artificial Intelligence
- Cloud
- GPU
- Infrastructure
website: https://www.qumulusai.com
---
