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
  url: https://cellares.com
- group: company
  title: ''
  type: Blog
  url: https://www.cellares.com/news/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cellares.com/legal-privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cellares.com/legal-privacy
- group: auth
  href: https://artifacts.apis.io/cellares/security/cellares-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cellares-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/cellares/terms/cellares-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cellares-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cellares/privacy/cellares-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cellares-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cellares/eligibility/cellares-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cellares-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cellares/data-license/cellares-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cellares-data-license.yml
created: '2026-07-17'
description: Cellares is an Integrated Development and Manufacturing Organization (IDMO) for cell therapies, operating a global network of automated "Smart Factories." Its FDA-recognized Cell Shuttle platform delivers high-throughput, end-to-end, cGMP industrial-scale cell therapy manufacturing, and its Cell Q platform automates quality-control testing of cell therapy products. Smart Factories operate in South San Francisco (CA), Bridgewater (NJ), Leiden (Netherlands), and Kashiwa (Japan). Cellares was surfaced as a portfolio company of 8vc and profiled in the API Evangelist network; as a cell therapy manufacturing organization it publishes no public developer API surface at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cellares.png
layout: provider
modified: '2026-07-18'
name: Cellares
nav: Providers
network: true
overview: 'Cellares is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cell Therapy, Biotechnology, Manufacturing, and Life Sciences.


  Cellares'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.87
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cellares/cellares-2026-07-25T204855.png
security:
- kind: domain-security
  name: Cellares Domain Security
  slug: cellares-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cellares
tags:
- Company
- Cell Therapy
- Biotechnology
- Manufacturing
- Life Sciences
- Automation
- Quality Control
website: https://cellares.com
---
