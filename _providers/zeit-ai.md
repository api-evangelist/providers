---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Security
  url: https://mind.zeit-ai.com/docs/advanced-config/security-measures
- group: auth
  href: https://artifacts.apis.io/zeit-ai/security/zeit-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zeit-ai-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/dD0mL9psbw
- group: design
  href: https://artifacts.apis.io/zeit-ai/lifecycle/zeit-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zeit-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zeit-ai/conformance/zeit-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zeit-ai-conformance.yml
- group: other
  href: https://artifacts.apis.io/zeit-ai/hosts/zeit-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zeit-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/zeit-ai/integrations/zeit-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zeit-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zeit-ai/vendors/zeit-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zeit-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.zeit-ai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://mind.zeit-ai.com/docs/
- group: start
  title: ''
  type: GettingStarted
  url: https://mind.zeit-ai.com/docs/getting-started/how-to-login
- group: start
  title: ''
  type: Login
  url: https://mind.zeit-ai.com/app
- group: company
  title: ''
  type: Blog
  url: https://www.zeit-ai.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zeit-ai.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zeit-AI
- group: other
  title: ''
  type: Leadership
  url: https://www.zeit-ai.com/about-us
- group: company
  title: ''
  type: Newsroom
  url: https://www.zeit-ai.com/press
- group: auth
  href: https://artifacts.apis.io/zeit-ai/security/zeit-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeit-ai-domain-security.yml
- group: other
  title: ''
  type: DataResidency
  url: https://mind.zeit-ai.com/docs/advanced-config/security-measures
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.zeit-ai.com/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://mind.zeit-ai.com/docs/advanced-config/security-measures
coverage:
  checked: '2026-12-24'
  detail: Zeit AI sells ZeitMind as a hosted data-analytics application; its public docs at mind.zeit-ai.com/docs (12 pages per its sitemap) cover login, uploads, SAP connectivity and security but document no HTTP API, SDK, MCP server or machine-readable contract, and no spec answered on zeit-ai.com, www.zeit-ai.com or mind.zeit-ai.com.
  evidence:
  - status: 200
    url: https://mind.zeit-ai.com/docs/sitemap.xml
  - status: 200
    url: https://mind.zeit-ai.com/docs/platform/what-is-zeitmind
  - status: 200
    url: https://www.zeit-ai.com/
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Zeit AI (Zeit AI GmbH, Gersfeld, Germany, with Zeit AI Inc. in San Francisco; backed by Y Combinator) builds ZeitMind, an "autonomous data engineer" for mid-market companies. ZeitMind connects SAP, ERP, CRM, HRIS and other source systems, syncs them into a dedicated PostgreSQL database per project hosted in Germany (Azure Germany West Central), and lets business users and AI agents turn questions into dashboards, reports and internal applications in natural language. Zeit AI does not publish a public developer API, SDK or MCP server; its documentation covers the hosted application, SAP connectivity, security measures and LLM training policies.
image: https://cdn.prod.website-files.com/6902359088cc8683c4db0171/6926096eadad7878c244ee8f_zeitAI-opengraph-preview.png
layout: provider
modified: '2026-12-24'
name: Zeit AI
nav: Providers
network: true
overview: 'Zeit AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Analytics, Data Engineering, Artificial Intelligence, and Business Intelligence.


  Zeit AI''s developer surface includes documentation, getting-started guide, engineering blog, and 18 more developer resources.'
plans:
- name: Zeit AI Plans Pricing
  plan_count: 0
  slug: zeit-ai-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Zeit AI Rate Limits
  slug: zeit-ai-rate-limits
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 15.1
      score: 31.6
      weight: 0.15
    base: 19.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.04
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 51.8
    operational_transparency: 28.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: eu-ai-act
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zeit AI Domain Security
  slug: zeit-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zeit AI Vulnerability Disclosure
  slug: zeit-ai-vulnerability-disclosure
  summary_line: Hackerone · contact published
slug: zeit-ai
tags:
- Company
- Data Analytics
- Data Engineering
- Artificial Intelligence
- Business Intelligence
- SAP
- ERP
- PostgreSQL
- Germany
- Y Combinator
website: https://www.zeit-ai.com/
---
