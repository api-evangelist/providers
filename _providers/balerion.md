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
  href: https://artifacts.apis.io/balerion/security/balerion-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/balerion-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.balerion.ai/
- group: company
  title: ''
  type: Website
  url: https://balerion.ai
- group: other
  title: ''
  type: Company
  url: https://balerion.ai/company
- group: other
  title: ''
  type: Product
  url: https://balerion.ai/product
- group: company
  title: ''
  type: Press
  url: https://balerion.ai/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/balerion-ai
- group: other
  title: ''
  type: X
  url: https://x.com/BalerionAI
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/balerion-ai/
- group: auth
  href: https://artifacts.apis.io/balerion/security/balerion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/balerion-domain-security.yml
- group: other
  href: https://artifacts.apis.io/balerion/compliance/balerion-compliance.yml
  title: ''
  type: Attestations
  url: compliance/balerion-compliance.yml
created: '2026-07-17'
description: Balerion (Balerion AI) is a San Francisco-based agentic AI platform for mortgage loan origination, underwriting, and processing. Its flagship product, Loan Intelligence, is an agentic reasoning engine embedded directly into the origination workflow that automates the loan manufacturing lifecycle — complex high-precision income calculation, guideline validation, document checks, and identifying derogatory conditions in bank and credit data through underwriting and closing. The company raised a $6M seed round in April 2026 led by Kleiner Perkins with participation from Formation and BoxGroup, and was co-founded by CEO Naren Krishna (previously a founding member of Snowflake-acquired Ponder) and CTO Vishal Satish. Early customers include residential lender FM Home Loans. As of this profile Balerion publishes a marketing website only — no public API, developer portal, documentation, or SDKs are available.
image: https://framerusercontent.com/images/H8LKBpfDeGWelhLc2gAoFzNnHY.png
layout: provider
modified: '2026-07-18'
name: Balerion
nav: Providers
network: true
overview: Balerion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Mortgage, Lending, and Underwriting.
random_paper: 4
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 16.6
      score: 3.0
      weight: 0.15
    base: 8.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.41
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
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 6.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 3.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/balerion/balerion-2026-07-25T202302.png
security:
- kind: domain-security
  name: Balerion Domain Security
  slug: balerion-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Balerion Trust Center
  slug: balerion-trust-center
  summary_line: SOC 2 Type 1, SOC 2 Type 2, ISO 27001
slug: balerion
tags:
- Company
- Fintech
- Mortgage
- Lending
- Underwriting
- AI Agents
- Loan Origination
- Financial Services
website: https://balerion.ai
---
