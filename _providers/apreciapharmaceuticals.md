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
  url: https://aprecia.com/news/
- group: other
  href: https://artifacts.apis.io/apreciapharmaceuticals/hosts/apreciapharmaceuticals-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apreciapharmaceuticals-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aprecia.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aprecia.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://aprecia.com/resources/news/tradeshow-flyer/
- group: other
  title: ''
  type: Leadership
  url: https://aprecia.com/team/
- group: auth
  href: https://artifacts.apis.io/apreciapharmaceuticals/security/apreciapharmaceuticals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apreciapharmaceuticals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aprecia.com
- group: commercial
  href: https://artifacts.apis.io/apreciapharmaceuticals/terms/apreciapharmaceuticals-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apreciapharmaceuticals-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apreciapharmaceuticals/privacy/apreciapharmaceuticals-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apreciapharmaceuticals-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apreciapharmaceuticals/eligibility/apreciapharmaceuticals-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apreciapharmaceuticals-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apreciapharmaceuticals/data-license/apreciapharmaceuticals-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apreciapharmaceuticals-data-license.yml
coverage:
  checked: 2026-09-25
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.aprecia.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-25'
description: Apreciapharmaceuticals, operating as Aprecia Pharmaceuticals, is a pioneering specialty CDMO focused on 3D‑printed drug manufacturing. Founded in 2003 and based in Langhorne, PA, the company offers end‑to‑end development, clinical‑trial supply, and commercial‑scale production using FDA‑registered cGMP facilities. It is the world’s first to secure regulatory approval for a 3D‑printed medication (SPRITAM®) and continues to innovate in precision formulation, rapid prototyping, and flexible manufacturing to accelerate patient‑centered drug development.
image: https://aprecia.com/wp-content/uploads/2025/02/Aprecia-Logo-RGB_Horizontal-Full_Color.png
layout: provider
modified: '2026-10-06'
name: Apreciapharmaceuticals
nav: Providers
network: true
overview: 'Apreciapharmaceuticals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharmaceuticals, 3D Printing, CDMO, and FDA.


  Apreciapharmaceuticals'' developer surface includes engineering blog and 11 more developer resources.'
random_paper: 35
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 11.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.94
  coverage:
    artifact_dirs: 14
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
    discoverability: 51.8
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apreciapharmaceuticals/apreciapharmaceuticals-2026-10-11T100028.png
security:
- kind: domain-security
  name: Apreciapharmaceuticals Domain Security
  slug: apreciapharmaceuticals-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apreciapharmaceuticals
tags:
- Company
- Pharmaceuticals
- 3D Printing
- CDMO
- FDA
website: https://aprecia.com
---
