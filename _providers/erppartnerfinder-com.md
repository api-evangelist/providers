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
api_count: 1
apis:
- description: Provides access to partner data as JSON for Odoo implementation partners in the DACH region.
  name: ERP Partner Finder API
  slug: erp-partner-finder-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/erppartnerfinder-com/changelog/erppartnerfinder-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/erppartnerfinder-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/erppartnerfinder-com/llms/erppartnerfinder-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/erppartnerfinder-com-llms.txt
- group: other
  href: https://artifacts.apis.io/erppartnerfinder-com/hosts/erppartnerfinder-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/erppartnerfinder-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/erppartnerfinder-com/vendors/erppartnerfinder-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/erppartnerfinder-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.erppartnerfinder.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://erppartnerfinder.com/en/changelog
- group: auth
  href: https://artifacts.apis.io/erppartnerfinder-com/security/erppartnerfinder-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/erppartnerfinder-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://erppartnerfinder.com/
- group: docs
  title: ''
  type: Documentation
  url: https://erppartnerfinder.com/en/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://erppartnerfinder.com/en/find
created: '2026-11-07'
description: ERP Partner Finder is an independent, rule‑based directory of Odoo implementation partners serving the DACH region (Germany, Austria, Switzerland). It aggregates publicly available partner data, applies transparent ranking rules, and lets users request comparable offers within minutes. The service is free and aims to simplify the selection of the right Odoo partner for businesses across the region.
image: https://erppartnerfinder.com/en/opengraph-image?8ba7152a6c2715f3
layout: provider
modified: '2026-11-07'
name: ERP Partner Finder
nav: Providers
network: true
overview: 'ERP Partner Finder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ERP, Odoo, Partners, DACH, and Directory.


  ERP Partner Finder''s developer surface includes changelog, documentation, getting-started guide, and 7 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.41
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ERP Partner Finder Domain Security
  slug: erppartnerfinder-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: erppartnerfinder-com
tags:
- ERP
- Odoo
- Partners
- DACH
- Directory
website: https://erppartnerfinder.com/
---
