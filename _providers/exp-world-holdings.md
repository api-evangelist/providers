---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://www.expworldholdings.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.agnt.inc:443/ — a different registrable domain (expworldholdings.com -> agnt.inc), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Blog
  url: https://www.agnt.inc:443/news
- group: auth
  href: https://artifacts.apis.io/exp-world-holdings/security/exp-world-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exp-world-holdings-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.expworldholdings.com
- group: other
  title: ''
  type: Customers
  url: https://exprealty.com
- group: other
  title: ''
  type: Resources
  url: https://www.expworldholdings.com/news
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.expworldholdings.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.expworldholdings.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exp-world-holdings
- group: other
  href: https://artifacts.apis.io/exp-world-holdings/privacy/exp-world-holdings-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exp-world-holdings-privacy-policy.yml
created: '2026-05-04'
description: eXp World Holdings is the holding company for a portfolio of cloud-based, agent-centric real estate and technology businesses including eXp Realty, eXp Commercial, SUCCESS magazine, Frame, Realty Connect, and LuxVT. The company operates a virtual brokerage model powered by an immersive cloud workspace for agents. eXp World Holdings does not publish a public developer API portal.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exp-world-holdings.png
layout: provider
modified: '2026-10-06'
name: eXp World Holdings
nav: Providers
network: true
overview: 'eXp World Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Brokerage, PropTech, Cloud Workspace, and Fortune 500.


  eXp World Holdings'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.09
      facet: regulatory
      mean: 20.6
      score: 6.7
      weight: 0.15
    base: 7.31
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.23
  coverage:
    artifact_dirs: 5
    catalog_earned: 24.0
    catalog_earned_first_party: 0.0
    catalog_gap: 91.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exp-world-holdings/exp-world-holdings-2026-06-20T180934.png
security:
- kind: domain-security
  name: eXp World Holdings Domain Security
  slug: exp-world-holdings-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: exp-world-holdings
tags:
- Real Estate
- Brokerage
- PropTech
- Cloud Workspace
- Fortune 500
website: https://www.expworldholdings.com
---
