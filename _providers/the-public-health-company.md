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
  href: https://artifacts.apis.io/the-public-health-company/hosts/the-public-health-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-public-health-company-hosts.yml
- group: auth
  href: https://artifacts.apis.io/the-public-health-company/security/the-public-health-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-public-health-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://phc.health
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/phc-health
coverage:
  checked: '2026-12-24'
  detail: 'No first-party API surface found: phc.health failed the TLS handshake (no status) and http://phc.health returned 409 "error code: 1001" on 2026-12-24, api.phc.health exposed no contract, and every repo in the phc-health GitHub org is a fork of another project (OpenMetadata, act-now-coalition covid-data-model/can-scrapers, geotools) with no published OpenAPI, AsyncAPI, GraphQL, proto or WSDL.'
  evidence:
  - status: 0
    url: https://phc.health
  - status: 409
    url: http://phc.health
  - status: 200
    url: https://github.com/orgs/phc-health/repositories
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: The Public Health Company (PHC, also seen as PHC Global) is a US biosecurity and biothreat-intelligence company founded by Dr. Charity Dean. Third-party profiles describe a platform that combines proprietary data, AI/machine-learning alerting and expert analysis to help businesses, healthcare providers and public health systems anticipate and respond to infectious disease outbreaks and other biological threats. Its own domain is phc.health, linked from its GitHub organization phc-health.
image: https://avatars.githubusercontent.com/u/73858284
layout: provider
modified: '2026-12-24'
name: The Public Health Company
nav: Providers
network: true
overview: The Public Health Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Public Health, Biosecurity, Infectious Disease, and Health Intelligence.
random_paper: 4
score:
  band: minimal
  composite: 3.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.65
      facet: regulatory
      mean: 12.1
      score: 1.1
      weight: 0.15
    base: 5.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Public Health Company Domain Security
  slug: the-public-health-company-domain-security
  summary_line: DNSSEC · DMARC
slug: the-public-health-company
tags:
- Company
- Public Health
- Biosecurity
- Infectious Disease
- Health Intelligence
- Healthcare
website: https://phc.health
---
