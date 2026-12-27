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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/fenrock-ai/security/fenrock-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fenrock-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fenrock.ai/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fenrock-ai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/FenrockAI
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/fenrock
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/fenrock-ai
created: '2026-07-17'
description: Fenrock AI is a Y Combinator (W26) company building specialized AI agents for the banking back office. Founded in 2026 and based in San Francisco by Charu Sharma and Michael M., Fenrock overlays on a bank's existing systems and ingests internal policies and standard operating procedures to automate compliance, financial-crime, and loan-operations workflows without requiring data migration. Its agents assist analysts with alert triage, case investigation, suspicious-activity-report (SAR) drafting, quality assurance, enhanced due diligence, KYC/KYB reviews, and sanctions/PEP monitoring, while preserving bullet-proof audit logs designed to pass regulatory examinations. Fenrock positions itself as an AI workspace that lets a single analyst process many times the volume of financial-crime and money-laundering cases. This profile is an API Evangelist network company record; Fenrock is an enterprise product company with no public API, developer portal, or documentation surface at this
  time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fenrock-ai.png
layout: provider
modified: '2026-07-19'
name: Fenrock AI
nav: Providers
network: true
overview: Fenrock AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Banking, and Financial Services.
random_paper: 31
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.81
      facet: regulatory
      mean: 20.4
      score: 1.7
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.02
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 2.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fenrock-ai/fenrock-ai-2026-07-25T214335.png
security:
- kind: domain-security
  name: Fenrock AI Domain Security
  slug: fenrock-ai-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fenrock-ai
tags:
- Company
- Artificial Intelligence
- AI Agents
- Banking
- Financial Services
- Compliance
- Financial Crime
- RegTech
- AML
- KYC
- Fraud Prevention
- Back Office
website: https://www.fenrock.ai/
---
