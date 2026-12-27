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
  href: https://artifacts.apis.io/american-financial/security/american-financial-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/american-financial-domain-security.yml
coverage:
  checked: '2026-09-02'
  detail: The only host recorded for this profile, www.american-financial.com, is a parked domain listed for sale — it CNAMEs to traff-https.hugedomains.com and redirects to hugedomains.com/domain_profile.cfm?d=american-financial.com — so there is no company site, developer portal, or API surface behind this name at all; the Fortune 500 company of a similar name is American Financial Group, profiled separately as american-financial-group.
  evidence:
  - status: 200
    url: https://www.american-financial.com
  - status: 200
    url: https://www.hugedomains.com/domain_profile.cfm?d=american-financial.com
  - status: 404
    url: https://www.american-financial.com/.well-known/agent-card.json
  - status: 302
    url: https://www.american-financial.com/openapi.json
  reason: defunct
  state: none
created: '2024-11-15'
description: 'American Financial is a financial-services profile in the API Evangelist catalog for which no operating company could be resolved on 2026-09-02. The only host ever recorded for it, american-financial.com, is not run by a business: it is a CNAME to traff-https.hugedomains.com and redirects to a HugeDomains "this domain is for sale" listing, so there is no website, no developer program, no documentation and no machine-readable API artifact behind this name. The Fortune 500 insurance and annuities holding company American Financial Group, Inc. (NYSE: AFG, Great American Insurance Group) is a different company and is profiled separately in this catalog as american-financial-group, where its Great American Carrier Services APIs belong.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/american-financial.png
layout: provider
modified: '2026-09-02'
name: American Financial
nav: Providers
network: true
overview: American Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services and Finance.
random_paper: 10
score:
  band: minimal
  composite: 1.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.05
      facet: regulatory
      mean: 15.1
      score: 1.4
      weight: 0.15
    base: 3.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.88
  coverage:
    artifact_dirs: 4
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 1.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/american-financial/american-financial-2026-06-20T171914.png
security:
- kind: domain-security
  name: American Financial Domain Security
  slug: american-financial-domain-security
  summary_line: TLSv1.3
slug: american-financial
tags:
- Financial Services
- Finance
---
