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
- group: auth
  href: https://artifacts.apis.io/adagio-therapeutics/security/adagio-therapeutics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adagio-therapeutics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.invivyd.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://investors.invivyd.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.invivyd.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.invivyd.com/privacy/
created: '2026-07-17'
description: 'Adagio Therapeutics is a clinical-stage biopharmaceutical company founded in 2020 to discover, develop, and commercialize antibody-based therapies for serious infectious diseases, with an initial focus on SARS-CoV-2 and other respiratory viruses. Its lead programs centered on monoclonal antibody candidates engineered for high potency and broad, evolution-resistant neutralization. The company was renamed Invivyd, Inc. in 2023 (Nasdaq: IVVD) and now advances antibody medicines such as PEMGARDA and the VYD2311 candidate. It was surfaced as a portfolio company of GV (Google Ventures) and added to the API Evangelist network. As a life-sciences therapeutics company it publishes no public developer API, SDK, or documentation surface; this profile captures corporate identity and policy links only.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/adagio-therapeutics.png
layout: provider
modified: '2026-07-17'
name: Adagio Therapeutics
nav: Providers
network: true
overview: Adagio Therapeutics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Biotechnology, Pharmaceuticals, and Antibody Therapeutics.
random_paper: 35
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.71
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 7.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adagio-therapeutics/adagio-therapeutics-2026-07-25T181546.png
security:
- kind: domain-security
  name: Adagio Therapeutics Domain Security
  slug: adagio-therapeutics-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: adagio-therapeutics
tags:
- Company
- Life Sciences
- Biotechnology
- Pharmaceuticals
- Antibody Therapeutics
- Infectious Diseases
website: https://www.invivyd.com
---
