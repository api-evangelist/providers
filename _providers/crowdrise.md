---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://crowdrise.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.gofundme.com:443/c/crowdrise — a different registrable domain (crowdrise.com -> gofundme.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: GoFundMe
  type: ParentCompany
  url: https://apis.io/providers/gofundme/
- group: auth
  href: https://artifacts.apis.io/crowdrise/security/crowdrise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowdrise-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crowdrise.com
created: '2026-07-17'
description: CrowdRise was an online fundraising platform for charities, nonprofits, and personal causes, founded around 2010 by Edward Norton and Robert Wolfe. It let individuals, event participants, and organizations create fundraising pages, run peer-to-peer campaigns, and collect donations for good. CrowdRise was acquired by GoFundMe in 2017 and subsequently merged into the GoFundMe platform; the crowdrise.com domain now 301-redirects to gofundme.com/c/crowdrise. This profile originated as a Union Square Ventures portfolio lead; no independent developer portal, documented API, SDKs, or discovery surface remains, so the record is retained for provenance only.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/crowdrise.png
layout: provider
modified: '2026-07-18'
name: CrowdRise
nav: Providers
network: true
overview: CrowdRise is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Crowdfunding, Fundraising, Non-Profit, and Charity.
random_paper: 18
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.05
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
  previous_composite: 2.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crowdrise/crowdrise-2026-10-11T184607.png
security:
- kind: domain-security
  name: CrowdRise Domain Security
  slug: crowdrise-domain-security
  summary_line: TLSv1.3 · HSTS
slug: crowdrise
tags:
- Company
- Crowdfunding
- Fundraising
- Non-Profit
- Charity
- Donations
- Payments
- Acquired
website: https://crowdrise.com
---
