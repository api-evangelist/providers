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
api_count: 1
apis:
- description: Documentation for GLOBALG.A.P. APIs and developer resources.
  name: GlobalG.A.P. API Documentation
  slug: globalg-a-p-api-documentation
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/globalgap-org/changelog/globalgap-org-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/globalgap-org-changelog.yml
- group: other
  href: https://artifacts.apis.io/globalgap-org/hosts/globalgap-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/globalgap-org-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://globalgap.org/terms/
- group: start
  title: ''
  type: SignUp
  url: https://globalgap.org/capacity-building/registered-trainer-program/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://globalgap.org/privacy/
- group: auth
  href: https://artifacts.apis.io/globalgap-org/security/globalgap-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/globalgap-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://globalgap.org/
- group: docs
  title: ''
  type: Documentation
  url: https://globalgap.org/about/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://globalgap.org/supply-chain-portal/
- group: company
  title: ''
  type: Blog
  url: https://globalgap.org/news/
coverage:
  checked: '2026-11-09'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 404
    url: https://globalgap.org/openapi.json
  - status: 404
    url: https://api-doc.globalgap.org/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: GLOBALG.A.P. provides smart farm assurance solutions, setting standards and offering certification, capacity‑building, and IT platforms for agriculture, aquaculture and floriculture worldwide. The organization supports producers, certification bodies and buyers across more than 130 countries, delivering tools, training and a supply‑chain portal to ensure responsible farming practices.
layout: provider
modified: '2026-11-09'
name: GLOBALG.A.P.
nav: Providers
network: true
overview: 'GLOBALG.A.P. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Certification, Sustainability, and Technology.


  GLOBALG.A.P.''s developer surface includes changelog, signup flow, documentation, engineering blog, and 6 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.46
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 53.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.5
  provenance: null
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
screenshot: https://apis.io/screenshots/globalgap-org/globalgap-org-2026-12-08T212516.png
security:
- kind: domain-security
  name: GLOBALG.A.P. Domain Security
  slug: globalgap-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: globalgap-org
tags:
- Company
- Agriculture
- Certification
- Sustainability
- Technology
website: https://globalgap.org/
---
