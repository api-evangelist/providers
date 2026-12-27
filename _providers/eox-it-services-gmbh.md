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
  band: agent-aware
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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/eox-it-services-gmbh/mcp/eox-it-services-gmbh-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/eox-it-services-gmbh-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/eox-it-services-gmbh/hosts/eox-it-services-gmbh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eox-it-services-gmbh-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eox.at/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eox.at/privacy-notice/
- group: other
  title: ''
  type: Leadership
  url: https://www.eox.at/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/eox-a
- group: auth
  href: https://artifacts.apis.io/eox-it-services-gmbh/security/eox-it-services-gmbh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eox-it-services-gmbh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.eox.at
coverage:
  checked: '2026-10-26'
  detail: No public API documentation or machine-readable contracts were found for EOX IT Services GmbH.
  evidence:
  - status: 0
    url: https://api.eox.at/openapi.json
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: EOX IT Services GmbH provides IT consulting, cloud solutions, and digital transformation services based in Austria. The company focuses on delivering tailored technology strategies, managed services, and support for enterprises seeking to modernize their infrastructure. Through a portfolio that includes system integration, cybersecurity, and data analytics, EOX helps clients optimize operations and accelerate innovation.
image: https://eox.at/eox-twitter.jpg
layout: provider
modified: '2026-10-26'
name: EOX IT Services GmbH
nav: Providers
network: true
overview: EOX IT Services GmbH is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, IT Services, Cloud Solutions, Digital Transformation, and Consulting.
random_paper: 10
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 10.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 9.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/eox-it-services-gmbh/eox-it-services-gmbh-2026-11-03T131557.png
security:
- kind: domain-security
  name: EOX IT Services GmbH Domain Security
  slug: eox-it-services-gmbh-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: eox-it-services-gmbh
tags:
- Company
- IT Services
- Cloud Solutions
- Digital Transformation
- Consulting
website: http://www.eox.at
---
