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
  type: BlogRSS
  url: https://www.joinupside.com/news/feed/
- group: company
  title: ''
  type: Website
  url: https://joinupside.com/
- group: company
  title: ''
  type: Blog
  url: https://www.joinupside.com/news/
- group: operate
  title: ''
  type: Contact
  url: https://www.joinupside.com/contact/
- group: agent
  href: https://artifacts.apis.io/upsidehom/llms/upsidehom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/upsidehom-llms.txt
- group: auth
  href: https://artifacts.apis.io/upsidehom/security/upsidehom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upsidehom-domain-security.yml
created: '2026-07-17'
description: Upside (joinupside.com, originally UpsideHoM) is a housing-stability company for health plans and employers. It finds, houses, and stabilizes members whose housing instability disrupts health, care, and outcomes at scale - accepting referrals, assessing housing needs, executing stabilization or transitions, coordinating with community partners, and documenting outcomes for Medicaid and Medicare plans, health systems, and employer programs. A Techstars portfolio company, Upside publishes no public developer program or API surface as of 2026-07-21.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upsidehom.png
layout: provider
modified: '2026-10-06'
name: UpsideHoM
nav: Providers
network: true
overview: 'UpsideHoM is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Housing, Healthcare, Medicaid, and Medicare.


  UpsideHoM''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 4.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.46
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 4.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upsidehom/upsidehom-2026-09-02T165107.png
security:
- kind: domain-security
  name: UpsideHoM Domain Security
  slug: upsidehom-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: upsidehom
tags:
- Company
- Housing
- Healthcare
- Medicaid
- Medicare
- Social Determinants of Health
- Employers
website: https://joinupside.com/
---
