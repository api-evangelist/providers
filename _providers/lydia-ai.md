---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/lydia-ai/security/lydia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lydia-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lydia.ai
- group: company
  title: ''
  type: Blog
  url: https://lydia.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lydia.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://lydia.ai/contact
- group: other
  href: https://artifacts.apis.io/lydia-ai/privacy/lydia-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lydia-ai-privacy-policy.yml
created: '2026-07-17'
description: 'Lydia AI is an enterprise AI company whose flagship platform, ORCA, reasons through complex operational problems and delivers structured work product rather than chat replies. ORCA spans three domains: Content & Commerce (generating product content, campaign assets, and structured search data), Evidence & Analysis (analyzing large document sets for legal discovery), and Operations & Logistics (optimizing routing, dispatch, and disruption response). The company is a portfolio company of 500 Global. As of this enrichment pass Lydia AI exposes no public developer portal, API reference, or machine-readable API surface; engagement is via a book-a-demo/contact sales motion.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lydia-ai.png
layout: provider
modified: '2026-07-20'
name: Lydia AI
nav: Providers
network: true
overview: 'Lydia AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise AI, Automation, and Data Analysis.


  Lydia AI''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.19
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lydia-ai/lydia-ai-2026-07-25T225753.png
security:
- kind: domain-security
  name: Lydia AI Domain Security
  slug: lydia-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: lydia-ai
tags:
- Company
- Artificial Intelligence
- Enterprise AI
- Automation
- Data Analysis
- Logistics
- Legal Discovery
website: https://lydia.ai
---
