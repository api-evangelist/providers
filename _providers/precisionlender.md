---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://precisionlender.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.q2.com/products/relationship-pricing-and-profitability — a different registrable domain (precisionlender.com -> q2.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
- group: company
  title: ''
  type: Website
  url: https://precisionlender.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.q2.com/products/relationship-pricing-and-profitability
- group: start
  title: ''
  type: DeveloperPortal
  url: https://q2developer.com/
- group: operate
  title: ''
  type: Support
  url: https://support.precisionlender.com
- group: start
  title: ''
  type: Login
  url: https://application.precisionlender.com/DirectoryLogin/
- group: auth
  href: https://artifacts.apis.io/precisionlender/well-known/precisionlender-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/precisionlender-security.txt
- group: agent
  href: https://artifacts.apis.io/precisionlender/well-known/precisionlender-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/precisionlender-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://www.q2.com/security-vulnerabilities-reporting
- group: auth
  href: https://artifacts.apis.io/precisionlender/security/precisionlender-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/precisionlender-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/precisionlender/security/precisionlender-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precisionlender-domain-security.yml
created: '2026-07-17'
description: PrecisionLender is a relationship pricing and profitability platform for commercial banks, now part of Q2 Holdings (acquired 2019). It equips relationship managers, treasury officers, and credit teams to price and structure optimal commercial deals with total relationship visibility, in-deal collaboration, and "Andi", an AI coaching engine that surfaces in-the-moment pricing guidance. The product draws market-competitive intelligence from 150+ financial institutions and integrates into a bank's technology stack to reduce manual data entry. The standalone precisionlender.com site now redirects to the Q2 "Relationship Pricing and Profitability" product; there is no independent public PrecisionLender API, and Q2's developer surface (Q2 Innovation Studio) requires authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/precisionlender.png
layout: provider
modified: '2026-07-20'
name: PrecisionLender
nav: Providers
network: true
overview: 'PrecisionLender is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Commercial Banking, Lending, and Pricing.


  PrecisionLender''s developer surface includes documentation, support, and 8 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 20.4
      score: 11.7
      weight: 0.15
    base: 12.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.53
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/precisionlender/precisionlender-2026-09-02T151910.png
security:
- kind: domain-security
  name: PrecisionLender Domain Security
  slug: precisionlender-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PrecisionLender Vulnerability Disclosure
  slug: precisionlender-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: precisionlender
tags:
- Company
- Banking
- Commercial Banking
- Lending
- Pricing
- Profitability
- Financial Services
- Fintech
website: https://precisionlender.com/
---
