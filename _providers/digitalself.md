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
  href: https://artifacts.apis.io/digitalself/hosts/digitalself-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digitalself-hosts.yml
- group: other
  href: https://artifacts.apis.io/digitalself/vendors/digitalself-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digitalself-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digital-self.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/digitalself/security/digitalself-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digitalself-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.digital-self.com/
coverage:
  checked: '2026-11-30'
  detail: Homepage returns a JavaScript shell with no machine‑readable API documentation.
  evidence:
  - status: 200
    url: https://www.digital-self.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-30'
description: DigitalSelf is a private-company stock listed on the Forge Global marketplace, enabling investors to buy and sell shares of this emerging technology firm. The platform provides detailed pricing, valuation, and company information, while offering lower transaction fees for participants. DigitalSelf operates in the private market sector, focusing on innovative digital solutions, and is accessible through Forge’s secure trading environment for accredited investors and asset managers.
image: https://www.digital-self.com/digitalself-social-card-control-v15.jpg
layout: provider
modified: '2026-11-30'
name: DigitalSelf
nav: Providers
network: true
overview: DigitalSelf is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Watch Parties, Community, Monetisation, and Immersive Experiences.
random_paper: 0
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 6.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.58
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 46.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: DigitalSelf Domain Security
  slug: digitalself-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: digitalself
tags:
- Watch Parties
- Community
- Monetisation
- Immersive Experiences
website: https://www.digital-self.com/
---
