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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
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
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://simulation.ressl.ai
  baseurl_source: declared
  description: Discover mock SaaS providers granted to your organization
  name: Ressl Providers API
  slug: ressl-ai-providers-api
- baseURL: https://simulation.ressl.ai
  baseurl_source: declared
  description: Provision short-lived hosted mock SaaS APIs
  name: Ressl Snapshots API
  slug: ressl-ai-snapshots-api
artifact_total: 8
collections:
- collection_type: open
  name: Ressl Platform Providers API
  slug: open-ressl-ai-providers-api
- collection_type: open
  name: Ressl Platform Providers Snapshots API
  slug: open-ressl-ai-snapshots-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.ressl.ai/
- group: auth
  href: https://artifacts.apis.io/ressl-ai/security/ressl-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ressl-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ressl-ai/authentication/ressl-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ressl-ai-authentication.yml
- group: docs
  href: https://artifacts.apis.io/ressl-ai/openapi/_original/ressl-ai-platform-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/ressl-ai-platform-openapi.yml
- group: other
  href: https://artifacts.apis.io/ressl-ai/overlays/ressl-ai-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ressl-ai-platform-overlay.yaml
- group: design
  href: https://artifacts.apis.io/ressl-ai/errors/ressl-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ressl-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ressl-ai/conventions/ressl-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ressl-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/ressl-ai/lifecycle/ressl-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ressl-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ressl-ai/conformance/ressl-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ressl-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/ressl-ai/data-model/ressl-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ressl-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ressl-ai/well-known/ressl-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ressl-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/ressl-ai/mcp/ressl-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ressl-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ressl-ai/skills/ressl-ai-skill.md
  title: ''
  type: AgentSkill
  url: skills/ressl-ai-skill.md
- group: agent
  href: https://artifacts.apis.io/ressl-ai/llms/ressl-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ressl-ai-llms.txt
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ressl.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ressl.ai/api-reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ressl.ai/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://simulation.ressl.ai
- group: start
  title: ''
  type: SignUp
  url: https://simulation.ressl.ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ressl-ai
- group: operate
  title: ''
  type: Support
  url: https://join.slack.com/t/resslaiaiagen-czp2639/shared_invite/zt-2vpd5vabp-D9LpsJZRiweb7_OFnvIvhA
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ressl-ai/
created: '2026-07-17'
description: Ressl (ressl.ai) is a Y Combinator-backed platform that provisions hosted mock SaaS APIs for AI agents and evaluations. Its control-plane API lets you list the mock providers your organization is granted (for example jira, salesforce, slack, plus UI clones of Gmail Business and LinkedIn) and create a short-lived snapshot of one provider that returns a public HTTPS base URL your agent can call - no real customer tenant required. Snapshots carry deterministic or seeded synthetic data and expire on a TTL (default one hour, up to seven days). Control traffic runs on simulation.ressl.ai; provisioned mock traffic is served from *.mock.ressl.cc. Ressl helps teams train, benchmark, and deploy autonomous agents by giving them realistic SaaS surfaces to act against safely.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ressl-ai.png
layout: provider
modified: '2026-07-20'
name: Ressl
nav: Providers
network: true
overview: 'Ressl publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Providers API and Snapshots API. Tagged areas include Mock APIs, API Testing, AI Agents, Agent Evaluation, and Sandbox.


  The Ressl catalog on APIs.io includes 1 Spectral governance ruleset.


  Ressl''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, and 16 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Ressl API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: ressl-ai-rules
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 18.2
    contract_quality: 16.9
    developer_ergonomics: 60.5
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 27.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ressl-ai/ressl-ai-2026-09-02T153606.png
security:
- kind: authentication
  name: Ressl Authentication
  slug: ressl-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Ressl Domain Security
  slug: ressl-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: ressl
  slug: ressl-ai-skill
  url: https://artifacts.apis.io/ressl-ai/skills/ressl-ai-skill.md
slug: ressl-ai
tags:
- Mock APIs
- API Testing
- AI Agents
- Agent Evaluation
- Sandbox
- Developer Tools
- Synthetic Data
- Software-as-a-Service
website: https://www.ressl.ai/
---
