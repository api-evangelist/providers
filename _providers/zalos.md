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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.zalos.ai
- group: operate
  title: ''
  type: Support
  url: https://www.zalos.ai/contact-us
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.zalos.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.zalos.ai/security
- group: company
  title: ''
  type: Careers
  url: https://www.zalos.ai/careers
- group: company
  title: ''
  type: Newsroom
  url: https://www.zalos.ai/newsroom
- group: auth
  href: https://artifacts.apis.io/zalos/security/zalos-trust-center.yml
  title: Trust posture (SOC 2 Type II, GDPR)
  type: TrustCenter
  url: security/zalos-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/zalos/security/zalos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zalos-domain-security.yml
- group: other
  href: https://artifacts.apis.io/zalos/compliance/zalos-compliance.yml
  title: ''
  type: Attestations
  url: compliance/zalos-compliance.yml
created: '2026-07-17'
description: Zalos is a Y Combinator-backed (F25) company building AI "computer agents" for finance operations. Rather than integrating through APIs, its agents log into a company's existing systems — ERPs, accounting platforms, banks, invoicing and CFO tools such as NetSuite and SAP — and operate the user interface the way a human would, learned from screen recordings. Zalos automates repetitive, multi-step finance workflows including reconciliation, transaction categorization, billing, form filling, month-end close and cross-system KPI reporting, while building a living process graph of an organization's finance operations for documentation and compliance. Founded in 2025 by William Fairbairn (CEO) and Hung Hoang (CTO, previously Apple Pay), the company is based in London and San Francisco and raised a $3.6M seed round led by 14 Peaks. Because Zalos operates entirely through computer-use automation of third-party interfaces, it does not currently publish a public developer API, OpenAPI
  definition, SDKs or developer portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zalos.png
layout: provider
modified: '2026-07-21'
name: Zalos
nav: Providers
network: true
overview: 'Zalos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Agents, Finance, and Automation.


  Zalos'' developer surface includes support and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 10.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.9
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
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 8.9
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
screenshot: https://apis.io/screenshots/zalos/zalos-2026-09-02T171441.png
security:
- kind: domain-security
  name: Zalos Domain Security
  slug: zalos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Zalos Trust Center
  slug: zalos-trust-center
  summary_line: SOC 2 Type II, GDPR
slug: zalos
tags:
- Company
- Artificial Intelligence
- Agents
- Finance
- Automation
- FinOps
- Computer Use
- CFO
website: https://www.zalos.ai
---
