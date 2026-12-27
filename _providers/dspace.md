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
  href: https://artifacts.apis.io/dspace/hosts/dspace-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dspace-hosts.yml
- group: other
  href: https://artifacts.apis.io/dspace/vendors/dspace-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dspace-vendors.yml
- group: build
  href: https://artifacts.apis.io/dspace/packages/dspace-packages.yml
  title: ''
  type: SDKs
  url: packages/dspace-packages.yml
- group: build
  href: https://artifacts.apis.io/dspace/packages/dspace-packages.yml
  title: ''
  type: Packages
  url: packages/dspace-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://dspace.org/register-your-instance/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dspace.org/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://dspace.org/category/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DSpace
- group: auth
  href: https://artifacts.apis.io/dspace/security/dspace-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dspace-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dspace.org
- group: other
  href: https://artifacts.apis.io/dspace/privacy/dspace-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dspace-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://dspace.org
  reason: no-developer-program
  state: none
created: '2026-10-13'
description: DSpace is an open‑source digital repository platform used by thousands of academic, non‑profit and commercial organisations to preserve, manage and provide access to digital content. It offers flexible, multilingual support, integrates with services like ORCID and OpenAIRE, and is maintained by a global community under the Lyrasis umbrella.
layout: provider
modified: '2026-10-13'
name: DSpace
nav: Providers
network: true
overview: 'DSpace is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Open Source, Digital Repository, Academic, and Community.


  DSpace''s developer surface includes signup flow and 10 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 18.4
      score: 4.8
      weight: 0.15
    base: 11.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.3
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 9.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/dspace/dspace-2026-11-03T131105.png
security:
- kind: domain-security
  name: DSpace Domain Security
  slug: dspace-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dspace
tags:
- Company
- Open Source
- Digital Repository
- Academic
- Community
website: https://dspace.org
---
