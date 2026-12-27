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
- group: agent
  href: https://artifacts.apis.io/crowdflower/well-known/crowdflower-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crowdflower-well-known.yml
- group: other
  href: https://artifacts.apis.io/crowdflower/hosts/crowdflower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crowdflower-hosts.yml
- group: other
  href: https://artifacts.apis.io/crowdflower/vendors/crowdflower-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crowdflower-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.crowdgen.com/s/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.crowdgen.com/s/topic/0TOTR0000005U774AE/general-onboarding
- group: auth
  href: https://artifacts.apis.io/crowdflower/security/crowdflower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crowdflower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crowdgen.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.crowdgen.com/s/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://crowdgen.com/terms-of-service
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://crowdgen.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-11'
description: Crowdflower, now operating as CrowdGen under Appen, provides a platform connecting expert contributors with AI companies for data labeling, annotation, and specialized knowledge work. The service offers high‑pay freelance opportunities across domains such as accounting, healthcare, and finance, leveraging a global network of over 500,000 contributors. It supports AI model training, data quality assurance, and domain‑specific expertise for enterprise clients.
image: https://i0.wp.com/crowdgen.com/wp-content/uploads/2026/08/crowdgen-statement-A_specimen-block_centered.jpg?fit=1200%2C514&ssl=1
layout: provider
modified: '2026-10-11'
name: Crowdflower
nav: Providers
network: true
overview: 'Crowdflower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Artificial Intelligence, Crowdsourcing, and Marketplace.


  Crowdflower''s developer surface includes support, getting-started guide, documentation, and 6 more developer resources.'
random_paper: 38
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 11.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.13
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crowdflower/crowdflower-2026-11-03T125656.png
security:
- kind: domain-security
  name: Crowdflower Domain Security
  slug: crowdflower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crowdflower
tags:
- Company
- Data
- Artificial Intelligence
- Crowdsourcing
- Marketplace
website: https://crowdgen.com
---
