---
access_model:
  confidence: low
  gated: private
  gated_source:
  - tag:No Public API
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- group: company
  title: ''
  type: Blog
  url: https://www.limra.com/en/newsroom/
- group: auth
  href: https://artifacts.apis.io/limra/security/limra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/limra-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.limra.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/limra
- group: docs
  title: ''
  type: Documentation
  url: https://www.limra.com/en/solutions-and-services/data-exchange-standards/
- group: docs
  title: ''
  type: Documentation
  url: https://www.limra.com/en/solutions-and-services/data-exchange-standards/standards-documentation/
- group: company
  title: ''
  type: Website
  url: https://www.limra.com/en/research/
- group: commercial
  href: https://artifacts.apis.io/limra/plans/limra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/limra-plans-pricing.yml
created: '2026-07-11'
description: LIMRA is a member-based research and trade association for the life insurance and financial services industry, operating alongside LOMA under the LL Global umbrella. It provides industry research, sales and market data, benchmarking, experience studies, and professional development to member companies - primarily life insurers, annuity providers, and workplace benefits carriers. LIMRA does not operate a public developer API or developer portal. Its research, benchmarking, and experience-study data are delivered through the member-gated LIMRA.com portal, reports, and consortium programs rather than a programmatic interface. LIMRA's most API-relevant offering is the LIMRA Data Exchange (LDEx) Standards - free, industry-developed data exchange standards for workplace benefits (benefits enrollment management, benefits configuration management, and evidence of insurability) that define payloads in XML and JSON and, in recent releases, REST endpoints specified in OpenAPI 3.1. LDEx
  is a specification that insurance carriers and benefits administration platforms implement between themselves; LIMRA publishes the standard (registration required to download, membership not required) but does not host any live endpoints. This entry is an honest documentation stub kept for catalog completeness; it will be updated if LIMRA ever ships a hosted public API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/limra.png
layout: provider
modified: '2026-10-06'
name: LIMRA
nav: Providers
network: true
overview: 'LIMRA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Life Insurance, Insurance Research, Benchmarking, Financial Services, and Employee Benefits.


  LIMRA''s developer surface includes engineering blog, documentation, and 6 more developer resources.'
plans:
- name: LIMRA Plans Pricing
  plan_count: 2
  slug: limra-plans-pricing
random_paper: 13
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.19
      facet: regulatory
      mean: 16.6
      score: 2.0
      weight: 0.15
    base: 8.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.81
  coverage:
    artifact_dirs: 6
    catalog_earned: 29.0
    catalog_earned_first_party: 0.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 2.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/limra/limra-2026-07-25T225211.png
security:
- kind: domain-security
  name: LIMRA Domain Security
  slug: limra-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: limra
tags:
- Life Insurance
- Insurance Research
- Benchmarking
- Financial Services
- Employee Benefits
- Data Exchange Standards
- Trade Association
website: https://www.limra.com
---
