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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/levocred-ai/security/levocred-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/levocred-ai-domain-security.yml
- group: company
  title: Levocred AI
  type: Website
  url: https://www.levocred.com/
- group: start
  title: Levo application sign-in
  type: Login
  url: https://app.levocred.com/auth/sign-in
- group: auth
  title: Levocred Trust Center
  type: TrustCenter
  url: https://trust.levocred.com/
- group: auth
  href: https://artifacts.apis.io/levocred-ai/security/levocred-ai-domain-security.yml
  title: Domain security posture
  type: DomainSecurity
  url: security/levocred-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/levocred-ai/llms/levocred-ai-llms.txt
  title: llms.txt
  type: LLMsTxt
  url: llms/levocred-ai-llms.txt
- group: company
  title: LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/levocred-ai/
created: '2026-07-17'
description: 'Levocred AI builds an AI operating system for structured credit operations, serving both credit funds (lenders) and loan originators from a single platform. Its product, Levo, ingests loan tapes, credit agreements, servicer reports and bank feeds, then automates analytical work a credit team would otherwise do by hand: generating lender-ready borrowing base reports, monitoring covenants for breaches in real time rather than at month-end, drafting credit analyses and investment committee memos, assembling lender packages, consolidating treasury and cash visibility across facilities, and maintaining a centralized facility workspace as a single source of truth. The company is a Y Combinator Summer 2026 company based in San Francisco and reports monitoring $500M in capital across 10+ facilities. As of this profile Levocred publishes no public API, developer portal, or API documentation; the product is delivered as a hosted web application.'
image: https://www.levocred.com/apple-touch-icon.png
layout: provider
modified: '2026-07-19'
name: Levocred AI
nav: Providers
network: true
overview: Levocred AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Financial Services, Private Credit, and Lending.
random_paper: 19
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/levocred-ai/levocred-ai-2026-10-11T110411.png
security:
- kind: domain-security
  name: Levocred AI Domain Security
  slug: levocred-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Levocred AI Trust Center
  slug: levocred-ai-trust-center
  summary_line: trust center published
slug: levocred-ai
tags:
- Company
- Artificial Intelligence
- Financial Services
- Private Credit
- Lending
- Credit Risk
- Fintech
- Y Combinator
website: https://www.levocred.com/
---
