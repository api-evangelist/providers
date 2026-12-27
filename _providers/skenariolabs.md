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
  band: agent-aware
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
    mcp_server: verified
    mcp_tool_quality: full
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
  score: 12.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://skenariolabs.com/
- group: company
  title: ''
  type: About
  url: https://skenariolabs.com/about/
- group: company
  title: ''
  type: Blog
  url: https://skenariolabs.com/insights/
- group: operate
  title: ''
  type: Support
  url: https://skenariolabs.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skenariolabs.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skenariolabs.com/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/skenariolabs/llms/skenariolabs-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skenariolabs-llms.txt
- group: agent
  href: https://artifacts.apis.io/skenariolabs/well-known/skenariolabs-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skenariolabs-well-known.yml
- group: auth
  href: https://artifacts.apis.io/skenariolabs/security/skenariolabs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skenariolabs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/skenariolabs/terms/skenariolabs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skenariolabs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skenariolabs/privacy/skenariolabs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skenariolabs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skenariolabs/eligibility/skenariolabs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skenariolabs-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/skenariolabs/data-license/skenariolabs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skenariolabs-data-license.yml
created: '2026-07-17'
description: SkenarioLabs is a Helsinki-based real estate finance data intelligence company (founded 2015) that turns fragmented building data into auditable, asset-level intelligence for European banks and financial institutions. From a single address it reconstructs complete building profiles covering automated valuation, climate and transition risk, energy performance, technical condition, and renovation potential — aligned with CRREM, EU Taxonomy, ECB, EBA, CRR3, MEPS, and SFDR frameworks. It serves 200+ institutional clients monitoring over 60 billion euros of collateral and scores more than one million assets monthly. SkenarioLabs delivers its intelligence ad hoc into loan origination, portfolio audit, and continuous risk-monitoring workflows rather than through a public self-serve developer API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skenariolabs.png
layout: provider
mcp_servers:
- description: Remote MCP server at skenariolabs.com over HTTP; 3 tools listed.
  name: SkenarioLabs MCP Server
  slug: skenariolabs
modified: '2026-07-21'
name: SkenarioLabs
nav: Providers
network: true
overview: 'SkenarioLabs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, PropTech, Property Valuation, and Climate Risk.


  SkenarioLabs'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.37
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 12.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/skenariolabs/skenariolabs-2026-09-02T155711.png
security:
- kind: domain-security
  name: SkenarioLabs Domain Security
  slug: skenariolabs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skenariolabs
tags:
- Company
- Real Estate
- PropTech
- Property Valuation
- Climate Risk
- ESG
- Real Estate Finance
- Data Intelligence
website: https://skenariolabs.com/
---
