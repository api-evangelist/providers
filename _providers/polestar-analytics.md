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
api_count: 1
apis:
- description: API for workforce analytics as described in the PDF documentation.
  name: Workforce Insights API
  slug: workforce-insights-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/polestar-analytics/conformance/polestar-analytics-conformance.yml
  title: ''
  type: Conformance
  url: conformance/polestar-analytics-conformance.yml
- group: agent
  href: https://artifacts.apis.io/polestar-analytics/llms/polestar-analytics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/polestar-analytics-llms.txt
- group: other
  href: https://artifacts.apis.io/polestar-analytics/hosts/polestar-analytics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/polestar-analytics-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.polestaranalytics.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.polestaranalytics.com/ebook/pricing-analytics
- group: company
  title: ''
  type: Newsroom
  url: https://www.polestaranalytics.com/news/year-2035-boardroom-future
- group: docs
  title: ''
  type: Documentation
  url: https://www.polestaranalytics.com/docs/workforce-insights.pdf
- group: company
  title: ''
  type: Blog
  url: https://www.polestaranalytics.com/blog
- group: auth
  href: https://artifacts.apis.io/polestar-analytics/security/polestar-analytics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/polestar-analytics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.polestaranalytics.com
coverage:
  checked: '2026-12-20'
  detail: Documentation PDF provides API details but no machine‑readable OpenAPI spec was found.
  evidence:
  - status: '000'
    url: https://api.polestaranalytics.com/open*
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Polestar Analytics builds enterprise AI solutions that bring data, agents, and governance to production on existing cloud platforms. Their services include AI‑ready data pipelines, agentic AI applications, MLOps, and AI governance tools, delivered through pre‑built domain apps and a customizable platform. The company focuses on sectors such as finance, retail, and healthcare, helping clients accelerate AI adoption while maintaining control and compliance.
image: https://www.polestaranalytics.com/og/ai-and-analytics-services-company-in-usa-polesar-analytics-banner-image.png
layout: provider
modified: '2026-12-19'
name: Polestar Analytics
nav: Providers
network: true
overview: 'Polestar Analytics is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Services, Data Engineering, AI Agents, Cloud Infrastructure, and MLOps.


  Polestar Analytics'' developer surface includes pricing, documentation, engineering blog, and 7 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 12.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Polestar Analytics Domain Security
  slug: polestar-analytics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: polestar-analytics
tags:
- AI Services
- Data Engineering
- AI Agents
- Cloud Infrastructure
- MLOps
- AI Governance
- Business Intelligence
website: https://www.polestaranalytics.com
---
