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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Versioned REST API for managing third-party cyber risk — search and create third parties, answer inherent-risk scoping questions, apply tags, read inherent and residual risk profiles, and bulk-export '
  name: CyberGRX Global Risk Exchange API
  slug: cybergrx-global-risk-exchange-api
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://www.cybergrx.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.cybergrx.com/v1/swagger/
- group: docs
  title: ''
  type: Documentation
  url: https://www.processunity.com/cybergrx-product-guide/
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/CyberGRX/api-examples/blob/master/HOW-TO.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CyberGRX
- group: operate
  title: ''
  type: Support
  url: https://processunity.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.processunity.com/resources/blogs/
- group: auth
  href: https://artifacts.apis.io/cybergrx/authentication/cybergrx-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cybergrx-authentication.yml
- group: design
  href: https://artifacts.apis.io/cybergrx/conventions/cybergrx-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cybergrx-conventions.yml
- group: design
  href: https://artifacts.apis.io/cybergrx/data-model/cybergrx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cybergrx-data-model.yml
- group: design
  href: https://artifacts.apis.io/cybergrx/lifecycle/cybergrx-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cybergrx-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/cybergrx/sandbox/cybergrx-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cybergrx-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/cybergrx/mcp/cybergrx-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cybergrx-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cybergrx/llms/cybergrx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cybergrx-llms.txt
- group: agent
  href: https://artifacts.apis.io/cybergrx/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/cybergrx/security/cybergrx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybergrx-domain-security.yml
created: '2026-07-17'
description: CyberGRX is a third-party cyber risk management platform — the Global Risk Exchange (GRX) — that helps organizations assess, monitor, and reduce risk across their vendor and supplier ecosystem. It combines a shared library of standardized vendor risk assessments with analytics for inherent and residual risk, control gaps, and findings. CyberGRX was acquired by ProcessUnity in 2023 and is now delivered as the ProcessUnity Global Risk Exchange. It exposes a versioned REST API (v1, bulk-v1, v2) authenticated with an account API token passed in the Authorization header, including a Bulk API that returns an entire third-party ecosystem — residual risk, control scores, and findings — in a single request, plus first-party Python examples and Go/Splunk connectors.
image: https://avatars.githubusercontent.com/u/20931711?v=4
layout: provider
modified: '2026-07-18'
name: CyberGRX
nav: Providers
network: true
overview: 'CyberGRX is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Third-Party Risk Management, Risk Management, and GRC.


  CyberGRX''s developer surface includes API reference, documentation, getting-started guide, support, engineering blog, authentication, sandbox, and 9 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 17.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.67
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 16.7
  provenance:
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cybergrx/cybergrx-2026-07-25T211027.png
security:
- kind: authentication
  name: CyberGRX Authentication
  slug: cybergrx-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: CyberGRX Domain Security
  slug: cybergrx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Export ecosystem residual risk in bulk
  slug: cybergrx-export-ecosystem-risk
  url: https://artifacts.apis.io/cybergrx/skills/cybergrx-export-ecosystem-risk.md
- name: Onboard and profile a third party
  slug: cybergrx-onboard-third-party
  url: https://artifacts.apis.io/cybergrx/skills/cybergrx-onboard-third-party.md
slug: cybergrx
tags:
- Company
- Cybersecurity
- Third-Party Risk Management
- Risk Management
- GRC
- Security Assessment
website: https://www.cybergrx.com/
---
