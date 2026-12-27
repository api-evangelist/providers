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
- group: design
  href: https://artifacts.apis.io/layers/conformance/layers-conformance.yml
  title: ''
  type: Conformance
  url: conformance/layers-conformance.yml
- group: agent
  href: https://artifacts.apis.io/layers/llms/layers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layers-llms.txt
- group: other
  href: https://artifacts.apis.io/layers/hosts/layers-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/layers-hosts.yml
- group: other
  href: https://artifacts.apis.io/layers/vendors/layers-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/layers-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.layers.bio/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.layers.bio/privacy
- group: start
  title: ''
  type: Login
  url: https://www.layers.bio/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.layers.bio/blog
- group: auth
  href: https://artifacts.apis.io/layers/security/layers-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layers-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.layers.bio/
coverage:
  detail: Layers provides health measurement services but does not publish a developer program or public API documentation.
  evidence:
  - status: 200
    url: https://www.layers.bio/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Layers provides clinical skin imaging and health measurement services across major US cities, delivering combined reports that show changes and improvements in skin health. The platform aggregates data from San Francisco, Los Angeles, and New York to give users actionable insights into their skin condition and overall wellness.
image: https://www.layers.bio/opengraph-image.jpg?opengraph-image.0.xjtgeh0xcgw.jpg
layout: provider
modified: '2026-12-20'
name: Layers
nav: Providers
network: true
overview: 'Layers is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health Tech, Clinical, Imaging, and Data Analytics.


  Layers'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 13.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.77
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Layers Domain Security
  slug: layers-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: layers
tags:
- Company
- Health Tech
- Clinical
- Imaging
- Data Analytics
website: https://www.layers.bio/
---
