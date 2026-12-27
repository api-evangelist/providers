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
  href: https://artifacts.apis.io/stepstone/hosts/stepstone-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stepstone-hosts.yml
- group: build
  href: https://artifacts.apis.io/stepstone/integrations/stepstone-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stepstone-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stepstone/vendors/stepstone-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stepstone-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thestepstonegroup.com/english/policies/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thestepstonegroup.com/english/policies/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.thestepstonegroup.com/english/newsroom/
- group: auth
  href: https://artifacts.apis.io/stepstone/security/stepstone-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stepstone-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.thestepstonegroup.com
coverage:
  checked: '2026-12-23'
  detail: The Stepstone Group website provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.thestepstonegroup.com
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: The Stepstone Group helps companies hire the right talent through AI‑driven job marketplaces and programmatic recruitment marketing solutions. Founded in 1996, it operates globally with over 130 million applications and serves more than 70 000 customers annually. The company focuses on matching candidates to roles using proprietary technology, emphasizing sustainability, diversity, and a mission to connect people with suitable jobs worldwide.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stepstone.png
layout: provider
modified: '2026-07-17'
name: Stepstone
nav: Providers
network: true
overview: Stepstone is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Recruiting, Artificial Intelligence, and Talent.
random_paper: 37
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 8.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.5
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 2.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/stepstone/stepstone-2026-09-02T160849.png
security:
- kind: domain-security
  name: Stepstone Domain Security
  slug: stepstone-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stepstone
tags:
- Company
- Enterprise
- Recruiting
- Artificial Intelligence
- Talent
website: https://www.thestepstonegroup.com
---
