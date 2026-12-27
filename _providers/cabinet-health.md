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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/cabinet-health/security/cabinet-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cabinet-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cabinethealth.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cabinet-health/
created: '2026-07-17'
description: Cabinet Health is an end-to-end supply chain platform for private-label over-the-counter (OTC) medicines. The company develops, sources, manufactures, and delivers OTC products across 70+ active ingredients in tablet, softgel, capsule, liquid, powder, gummy, and chewable formats to retailers, wholesalers, and online marketplaces, emphasizing sustainable, refillable packaging and quality assurance at scale. Cabinet also produces its own certified B Corp consumer brand sold on Amazon and Target. It was surfaced as a Techstars portfolio company and added to the API Evangelist network; no public developer or API surface has been found for this provider.
image: https://cabinethealth.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Cabinet Health
nav: Providers
network: true
overview: Cabinet Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Pharmaceuticals, Over-the-Counter Medicine, and Supply Chain.
random_paper: 1
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.54
      facet: regulatory
      mean: 12.1
      score: 1.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.28
  coverage:
    artifact_dirs: 3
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.3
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
screenshot: https://apis.io/screenshots/cabinet-health/cabinet-health-2026-07-25T204202.png
security:
- kind: domain-security
  name: Cabinet Health Domain Security
  slug: cabinet-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cabinet-health
tags:
- Company
- Healthcare
- Pharmaceuticals
- Over-the-Counter Medicine
- Supply Chain
- Consumer Packaged Goods
- Sustainability
- Private Label
website: https://cabinethealth.com/
---
