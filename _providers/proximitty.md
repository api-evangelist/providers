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
  url: https://www.proximitty.ai
- group: company
  title: ''
  type: Blog
  url: https://www.proximitty.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.proximitty.ai/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:founders@proximitty.ai
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.proximitty.ai/
- group: auth
  href: https://artifacts.apis.io/proximitty/security/proximitty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proximitty-domain-security.yml
- group: other
  href: https://artifacts.apis.io/proximitty/privacy/proximitty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/proximitty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/proximitty/compliance/proximitty-compliance.yml
  title: ''
  type: Attestations
  url: compliance/proximitty-compliance.yml
created: '2026-07-17'
description: Proximitty is a Y Combinator-backed company building an AI operating system for commercial lending. Its platform deploys regulator-grade AI agents that ingest and parse borrower documents, spread financials, generate credit memos, automate loan operations, and continuously track covenants and closing obligations for FDIC-insured banks, credit unions, and non-bank lenders originating C&I, CRE, and SBA loans. The system is designed to align with SR 11-7 and OCC guidance on AI governance and third-party risk, and claims to compress underwriting from weeks to minutes while enabling loan closures in under ten days. Proximitty publishes no public developer API, OpenAPI specification, SDK, or developer portal; it is delivered as a hosted SaaS product, and its public surface is limited to a marketing site, blog, security/compliance page, and a hosted Trust Center.
image: https://proximitty.ai/images/og-image.png
layout: provider
modified: '2026-07-20'
name: Proximitty
nav: Providers
network: true
overview: 'Proximitty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Financial Services, and Commercial Lending.


  Proximitty''s developer surface includes engineering blog, support, and 6 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.46
      facet: regulatory
      mean: 16.6
      score: 6.9
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.17
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proximitty/proximitty-2026-09-02T152301.png
security:
- kind: domain-security
  name: Proximitty Domain Security
  slug: proximitty-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: proximitty
tags:
- Company
- Artificial Intelligence
- AI Agents
- Financial Services
- Commercial Lending
- Banking
- Fintech
- Underwriting
- Regulatory Compliance
website: https://www.proximitty.ai
---
