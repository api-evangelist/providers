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
- group: company
  title: ''
  type: Website
  url: https://saris.ai
- group: company
  title: ''
  type: Blog
  url: https://saris.ai/blog
- group: auth
  href: https://artifacts.apis.io/saris/security/saris-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saris-domain-security.yml
created: '2026-07-17'
description: Saris (saris.ai) is an enterprise AI company building AI workflow agents for banks and credit unions. Its platform automates multi-step back-office processes across lending, compliance, and operations — document processing, data validation, core-system updates, and compliance tracking — while keeping humans in control with full audit trails. Saris integrates with financial-technology platforms such as Fiserv and with model providers including OpenAI and Anthropic, and is a recommended CCUA partner for Northeast credit unions. The company raised a $28.8M Series A and is backed by 8vc. As of this enrichment pass Saris exposes no public API, developer portal, or documentation surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saris.png
layout: provider
modified: '2026-07-21'
name: Saris
nav: Providers
network: true
overview: 'Saris is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Financial Services, Banking, and Credit Union.


  Saris'' developer surface includes engineering blog and 2 more developer resources.'
random_paper: 26
score:
  band: minimal
  composite: 2.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.67
      facet: regulatory
      mean: 20.4
      score: 2.6
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.61
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 2.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/saris/saris-2026-09-02T154414.png
security:
- kind: domain-security
  name: Saris Domain Security
  slug: saris-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: saris
tags:
- Company
- Artificial Intelligence
- Financial Services
- Banking
- Credit Union
- Workflow Automation
- AI Agents
- Fintech
- Compliance
website: https://saris.ai
---
