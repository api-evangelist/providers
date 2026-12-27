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
- group: other
  href: https://artifacts.apis.io/beamimpact-com/vendors/beamimpact-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beamimpact-com-vendors.yml
- group: other
  href: https://artifacts.apis.io/beamimpact-com/hosts/beamimpact-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beamimpact-com-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beamimpact.com/
- group: auth
  href: https://artifacts.apis.io/beamimpact-com/security/beamimpact-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beamimpact-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beamimpact.com/
coverage:
  checked: '2026-10-26'
  detail: The provider's website is a JavaScript‑rendered single‑page app with no machine‑readable API spec discovered.
  evidence:
  - status: 200
    url: https://beamimpact.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-25'
description: Beam helps eCommerce brands boost conversion, average order value, and customer retention by making social impact transparent and gamified. Their platform enables brands to showcase charitable contributions, engage shoppers with impact-driven experiences, and drive measurable revenue lifts, typically around 10% increase. Beam’s solutions integrate with online stores to provide impact metrics, storytelling tools, and analytics, fostering sustainable growth and consumer loyalty.
image: https://framerusercontent.com/images/xpEVE8qzBPVDmbdahPeRiWVW9AY.png
layout: provider
modified: '2026-10-25'
name: Beam
nav: Providers
network: true
overview: 'Beam is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Impact, E-Commerce, Marketing, and Software-as-a-Service.


  Beam''s developer surface includes documentation and 4 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 4.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.91
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/beamimpact-com/beamimpact-com-2026-11-03T121636.png
security:
- kind: domain-security
  name: Beam Domain Security
  slug: beamimpact-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beamimpact-com
tags:
- Company
- Impact
- E-Commerce
- Marketing
- Software-as-a-Service
website: https://beamimpact.com/
---
