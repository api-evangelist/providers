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
  type: Blog
  url: https://www.usereframe.ai/blog/
- group: company
  title: ''
  type: Website
  url: https://www.usereframe.ai/
- group: start
  title: ''
  type: SignUp
  url: https://www.usereframe.ai/sign-up
- group: start
  title: ''
  type: Login
  url: https://www.usereframe.ai/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.usereframe.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.usereframe.ai/privacy
- group: agent
  href: https://artifacts.apis.io/usereframe/llms/usereframe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usereframe-llms.txt
- group: auth
  href: https://artifacts.apis.io/usereframe/security/usereframe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usereframe-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/usereframe/terms/usereframe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/usereframe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/usereframe/privacy/usereframe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/usereframe-privacy-policy.yml
created: '2026-07-17'
description: 'Reframe (usereframe.ai) is a San Francisco-based Y Combinator Winter 2026 company, founded in 2025 by Bryan Zin (previously a Product Design Engineer on the iPhone team at Apple) and Eric Wiener, building an AI-native hardware procurement platform. Reframe automates the manual procurement process in hardware supply chains: instead of emails and spreadsheets, AI agents handle purchase orders, supplier follow-ups, and part tracking for both COTS and custom-manufactured components, with Slack and Gmail integrations for team workflows. This API Evangelist profile tracks Reframe as a company in the network; the company does not currently publish a public developer API.'
image: https://www.usereframe.ai/apple-touch-icon.png
layout: provider
modified: '2026-10-06'
name: Reframe
nav: Providers
network: true
overview: 'Reframe is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Supply Chain, Procurement, and AI Agents.


  Reframe''s developer surface includes engineering blog, signup flow, and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.6
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 5.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/usereframe/usereframe-2026-09-02T165237.png
security:
- kind: domain-security
  name: Reframe Domain Security
  slug: usereframe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: usereframe
tags:
- Company
- Hardware
- Supply Chain
- Procurement
- AI Agents
- Manufacturing
- Purchase Orders
- B2B
website: https://www.usereframe.ai/
---
