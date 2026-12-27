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
  href: https://artifacts.apis.io/icpsr/hosts/icpsr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/icpsr-hosts.yml
- group: other
  href: https://artifacts.apis.io/icpsr/vendors/icpsr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/icpsr-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.icpsr.umich.edu/sites/icpsr/about/policies/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.icpsr.umich.edu/sites/icpsr/news
- group: auth
  href: https://artifacts.apis.io/icpsr/security/icpsr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/icpsr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.icpsr.umich.edu
- group: docs
  title: ''
  type: Documentation
  url: https://www.icpsr.umich.edu/sites/icpsr/help
- group: other
  href: https://artifacts.apis.io/icpsr/privacy/icpsr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/icpsr-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.icpsr.umich.edu
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: The Inter-university Consortium for Political and Social Research (ICPSR) at the University of Michigan provides a curated archive of social science data, offering tools for data discovery, access, and management. It supports researchers, educators, and policymakers with datasets spanning health, politics, economics, and more, and provides documentation, help guides, and membership resources.
image: https://wpvip.icpsr.umich.edu/icpsr/wp-content/uploads/sites/11/2026_Small-widget2.png
layout: provider
modified: '2026-10-13'
name: ICPSR
nav: Providers
network: true
overview: 'ICPSR is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Research, Social Science, and Archives.


  ICPSR''s developer surface includes documentation and 7 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 8.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 9.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.21
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 8.2
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/icpsr/icpsr-2026-11-03T133617.png
security:
- kind: domain-security
  name: ICPSR Domain Security
  slug: icpsr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: icpsr
tags:
- Company
- Data
- Research
- Social Science
- Archives
website: https://www.icpsr.umich.edu
---
