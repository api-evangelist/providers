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
  href: https://artifacts.apis.io/boxpower/hosts/boxpower-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boxpower-hosts.yml
- group: other
  href: https://artifacts.apis.io/boxpower/vendors/boxpower-vendors.yml
  title: ''
  type: Vendors
  url: vendors/boxpower-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://boxpower.io/team
- group: auth
  href: https://artifacts.apis.io/boxpower/security/boxpower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boxpower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boxpower.io
- group: company
  title: ''
  type: Blog
  url: https://boxpower.io/blog
- group: company
  title: ''
  type: AboutUs
  url: https://boxpower.io/about-us
- group: company
  title: ''
  type: Careers
  url: https://boxpower.io/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boxpower.io/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://boxpower.io/legal/terms-of-use
- group: commercial
  href: https://artifacts.apis.io/boxpower/terms/boxpower-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boxpower-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boxpower/privacy/boxpower-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boxpower-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/boxpower/data-license/boxpower-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boxpower-data-license.yml
coverage:
  checked: '2026-10-05'
  detail: The provider's website presents only HTML pages without any discoverable OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://boxpower.io
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: BoxPower designs, deploys, and operates utility‑grade distributed energy infrastructure at the grid edge. It provides turnkey microgrid solutions, including solar‑plus‑storage containers, software platforms, and services for utilities, developers, and communities, enabling rapid, reliable, and clean power delivery where traditional grid expansion is slow or costly.
image: https://cdn.prod.website-files.com/670d01fbeb728f367fca2449/68243b5e898b9103448ef86b_boxpower.jpg
layout: provider
modified: '2026-10-03'
name: Boxpower
nav: Providers
network: true
overview: 'Boxpower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Microgrid, Renewables, and Infrastructure.


  Boxpower''s developer surface includes engineering blog and 12 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 11.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.39
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boxpower/boxpower-2026-11-03T122410.png
security:
- kind: domain-security
  name: Boxpower Domain Security
  slug: boxpower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boxpower
tags:
- Company
- Energy
- Microgrid
- Renewables
- Infrastructure
website: https://boxpower.io
---
