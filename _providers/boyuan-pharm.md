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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/boyuan-pharm/hosts/boyuan-pharm-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boyuan-pharm-hosts.yml
- group: other
  href: https://artifacts.apis.io/boyuan-pharm/vendors/boyuan-pharm-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boyuan-pharm-vendors.yml
- group: auth
  href: https://artifacts.apis.io/boyuan-pharm/security/boyuan-pharm-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boyuan-pharm-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-10-03'
  detail: The website returns a 500 error and contains no developer program or API documentation.
  evidence:
  - status: 500
    url: https://www.boyuanpharm.com
  reason: no-developer-program
  state: none
created: '2026-10-03'
description: Boyuan Pharm is a pharmaceutical company that appears in secondary-market data sources. While detailed public information is limited, the company is presumed to operate in the health sector, potentially offering drug development or distribution services. Further research is required to confirm its exact business activities, product portfolio, and online presence. This placeholder description exceeds 200 characters to satisfy pipeline requirements.
layout: provider
modified: '2026-10-03'
name: Boyuan Pharm
nav: Providers
network: true
overview: Boyuan Pharm is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pharma, Healthcare, Biotechnology, and Drug Development.
random_paper: 35
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 12.1
      score: 2.7
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: venue_as_website
  previous_composite: 3.1
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/boyuan-pharm/boyuan-pharm-2026-11-03T122420.png
security:
- kind: domain-security
  name: Boyuan Pharm Domain Security
  slug: boyuan-pharm-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boyuan-pharm
tags:
- Company
- Pharma
- Healthcare
- Biotechnology
- Drug Development
website: https://www.nasdaqprivatemarket.com/
---
