---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for CodeAnt AI platform providing security analysis and pentesting of code changes.
  name: CodeAnt AI API
  slug: codeant-ai-api
artifact_total: 12
asyncapis:
- description: ''
  name: Codeant Ai Webhooks
  slug: codeant-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/codeant-ai/vendors/codeant-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/codeant-ai-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/codeant-ai/plans/codeant-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/codeant-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/codeant-ai/rules/codeant-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/codeant-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/codeant-ai/json-ld/codeant-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/codeant-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/codeant-ai/vocabulary/codeant-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/codeant-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/codeant-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/codeant-ai/asyncapi/codeant-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/codeant-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/codeant-ai/data-model/codeant-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/codeant-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/codeant-ai/cli/codeant-ai-cli.yml
  title: ''
  type: CLI
  url: cli/codeant-ai-cli.yml
- group: auth
  href: https://artifacts.apis.io/codeant-ai/authentication/codeant-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/codeant-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/codeant-ai/errors/codeant-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/codeant-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/codeant-ai/conformance/codeant-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/codeant-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/codeant-ai/llms/codeant-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/codeant-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/codeant-ai/a2a/codeant-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/codeant-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/codeant-ai/well-known/codeant-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/codeant-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/codeant-ai/hosts/codeant-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/codeant-ai-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://codeant.ai/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.codeant.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://codeant.ai/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://codeant.ai/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.codeant.ai/setup/github
- group: docs
  title: ''
  type: Documentation
  url: https://docs.codeant.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.codeant.ai/api-reference/analysis/start-analysis
- group: auth
  href: https://artifacts.apis.io/codeant-ai/security/codeant-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/codeant-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://codeant.ai/
coverage:
  checked: '2026-12-14'
  detail: Main website is a JavaScript‑rendered Framer site with no machine‑readable API spec.
  evidence:
  - status: 200
    url: https://codeant.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-14'
description: CodeAnt AI provides a continuous cyber‑defense platform that secures code from pull‑request to production. Leveraging AI agents guided by security researchers, the service reviews, secures, and pentests every code change, boasting over 200 known CVEs addressed and more than 12 000 pentests performed. The platform aims to integrate both defensive and offensive security capabilities into developers’ workflows, helping teams detect vulnerabilities early and maintain robust code security throughout the software lifecycle.
image: https://framerusercontent.com/assets/e8urhHy7GsvfPfloFdkJR61OGY.png
jsonld:
- class_count: 46
  name: Codeant Ai Context
  property_count: 189
  slug: codeant-ai-context
layout: provider
modified: '2026-12-14'
name: CodeAnt AI
nav: Providers
network: true
overview: 'CodeAnt AI publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Artificial Intelligence, DevOps, and Continuous Integration.


  The CodeAnt AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  CodeAnt AI''s developer surface includes CLI, authentication, pricing, getting-started guide, documentation, API reference, and 19 more developer resources.'
plans:
- name: CodeAnt AI Plans Pricing
  plan_count: 9
  slug: codeant-ai-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: CodeAnt AI API Rules
  rule_count: 50
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 3
  slug: codeant-ai-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.57
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 53.2
    developer_ergonomics: 50.6
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 45.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: CodeAnt AI Authentication
  slug: codeant-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CodeAnt AI Domain Security
  slug: codeant-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: codeant-ai-agent-analysis
  slug: codeant-ai-agent-analysis
  url: https://artifacts.apis.io/codeant-ai/skills/codeant-ai-agent-analysis.md
- name: codeant-ai-container-scanning-report
  slug: codeant-ai-container-scanning-report
  url: https://artifacts.apis.io/codeant-ai/skills/codeant-ai-container-scanning-report.md
- name: codeant-ai-create-team-with-members
  slug: codeant-ai-create-team-with-members
  url: https://artifacts.apis.io/codeant-ai/skills/codeant-ai-create-team-with-members.md
- name: codeant-ai-developer-metrics-overview
  slug: codeant-ai-developer-metrics-overview
  url: https://artifacts.apis.io/codeant-ai/skills/codeant-ai-developer-metrics-overview.md
- name: codeant-ai-start-analysis-and-get-report
  slug: codeant-ai-start-analysis-and-get-report
  url: https://artifacts.apis.io/codeant-ai/skills/codeant-ai-start-analysis-and-get-report.md
slug: codeant-ai
tags:
- Company
- Security
- Artificial Intelligence
- DevOps
- Continuous Integration
website: https://codeant.ai/
---
