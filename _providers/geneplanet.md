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
  href: https://artifacts.apis.io/geneplanet/hosts/geneplanet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geneplanet-hosts.yml
- group: other
  href: https://artifacts.apis.io/geneplanet/vendors/geneplanet-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geneplanet-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://geneplanet.com/eu/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.geneplanet.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.geneplanet.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://geneplanet.com/eu/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.geneplanet.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.geneplanet.com/
- group: auth
  href: https://artifacts.apis.io/geneplanet/security/geneplanet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geneplanet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://geneplanet.com
coverage:
  checked: '2026-12-02'
  detail: GenePlanet provides genetic testing services and does not expose a public API.
  evidence:
  - status: 200
    url: https://geneplanet.com
  reason: not-a-software-company
  state: none
created: '2026-12-02'
description: GenePlanet provides home DNA testing kits, including Premium, MyLifestyle, and MyHealth tests, that deliver analyses of genetics related to diet, fitness, health risks, ancestry, and physical traits. The company also offers sequencing services and solutions for employee benefits, insurance companies, and laboratories. Results are delivered securely online with lifetime access and GDPR‑compliant data protection.
layout: provider
modified: '2026-12-02'
name: Geneplanet
nav: Providers
network: true
overview: 'Geneplanet is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Ancestry, Nutrition, Sports, and Insurance.


  Geneplanet''s developer surface includes support, engineering blog, documentation, and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.34
      facet: regulatory
      mean: 16.6
      score: 1.0
      weight: 0.15
    base: 9.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.24
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/geneplanet/geneplanet-2026-12-08T211614.png
security:
- kind: domain-security
  name: Geneplanet Domain Security
  slug: geneplanet-domain-security
  summary_line: TLSv1.3 · DMARC
slug: geneplanet
tags:
- Health
- Ancestry
- Nutrition
- Sports
- Insurance
- Employee Benefits
- Sequencing services
website: https://geneplanet.com
---
