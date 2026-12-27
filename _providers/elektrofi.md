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
- group: auth
  href: https://artifacts.apis.io/elektrofi/security/elektrofi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elektrofi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elektrofi.com/
- group: company
  title: ''
  type: About
  url: https://www.elektrofi.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.elektrofi.com/news
- group: other
  title: ''
  type: Team
  url: https://www.elektrofi.com/team
created: '2026-07-17'
description: Elektrofi is a Boston-based biopharmaceutical formulation technology company reinventing how biologic therapies are delivered to patients. Its Hypercon ultra-high-concentration microparticle platform and Elektroject process turn monoclonal antibodies, therapeutic proteins, and other large-molecule drugs into stable, syringe-injectable formulations suited to small-volume, at-home subcutaneous self-administration instead of intravenous infusion. The company has partnered with Eli Lilly and Janssen Biotech (Johnson & Johnson) on multi-target drug-delivery collaborations, and was acquired by Halozyme Therapeutics in November 2025. Elektrofi is a biotechnology company and does not publish a public developer API; this API Evangelist profile tracks it as a company entity within the network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/elektrofi.png
layout: provider
modified: '2026-07-19'
name: Elektrofi
nav: Providers
network: true
overview: 'Elektrofi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biotechnology, Pharmaceuticals, Drug Delivery, and Biologics.


  Elektrofi''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 5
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
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 2.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/elektrofi/elektrofi-2026-07-25T213115.png
security:
- kind: domain-security
  name: Elektrofi Domain Security
  slug: elektrofi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: elektrofi
tags:
- Company
- Biotechnology
- Pharmaceuticals
- Drug Delivery
- Biologics
- Formulation Technology
- Subcutaneous
- Life Sciences
website: https://www.elektrofi.com/
---
