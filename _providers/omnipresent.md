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
  title: ''
  type: SecondaryMarket
  url: https://www.hiive.com/securities/omnipresent-stock
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OmnipresentGroup
- group: design
  href: https://artifacts.apis.io/omnipresent/lifecycle/omnipresent-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/omnipresent-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/omnipresent/security/omnipresent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/omnipresent-domain-security.yml
coverage:
  checked: '2026-08-26'
  detail: Omnipresent was acquired by Deel in October 2025 and its entire web presence has been switched off — omnipresent.com keeps its Route 53 delegation and Google Workspace mail records but publishes no A record, so all 45 discovery probes across omnipresent.com, www.omnipresent.com and omnipresent.group (well-known, agent-card, openapi, swagger, graphql, mcp, llms.txt) failed at DNS resolution rather than returning any HTTP status.
  evidence:
  - status: 0
    url: https://omnipresent.com/
  - status: 0
    url: https://omnipresent.com/openapi.json
  - status: 0
    url: https://omnipresent.com/.well-known/agent-card.json
  - status: 0
    url: https://www.omnipresent.com/.well-known/security.txt
  - status: 0
    url: https://omnipresent.group/openapi.json
  - status: 200
    url: https://github.com/OmnipresentGroup
  - status: 200
    url: https://www.hiive.com/securities/omnipresent-stock
  reason: defunct
  state: none
created: '2026-08-26'
description: 'Omnipresent was a London-headquartered global employment company, founded in 2019 by Matthew Wilson and Guenther Eisinger, that acted as an Employer of Record so companies could hire, onboard, pay and manage employees and contractors in countries where they had no legal entity. Its platform handled local employment contracts, payroll, benefits, expenses and tax and labour compliance across more than 160 countries, and it sold packaged integrations with HR and payroll systems alongside an account-scoped REST API for custom integration work. The company raised roughly $138M, including a $120M Series B in March 2022 led by Kinnevik and Tencent, and was acquired by its competitor Deel in October 2025, after which clients, employees and contractors were migrated onto the Deel platform. Omnipresent never published a public developer portal, API reference or machine-readable specification, and its web presence has since been decommissioned: omnipresent.com now publishes only NS and
  Google Workspace MX records with no A record, www.omnipresent.com is NXDOMAIN, and the original omnipresent.group domain SERVFAILs at the registry. The company''s GitHub organization is still public but holds four forks and one archived internal tech-radar CSV, with no API contract of any kind. This profile is retained as a historical record; there is no API surface left to enrich.'
image: https://avatars.githubusercontent.com/u/61059189?v=4
layout: provider
modified: '2026-09-15'
name: Omnipresent
nav: Providers
network: true
overview: Omnipresent is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Employment, Payroll, and Employer of Record.
random_paper: 4
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 5
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: no_resolvable_host
  previous_composite: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/omnipresent/omnipresent-2026-09-02T150843.png
security:
- kind: domain-security
  name: Omnipresent Domain Security
  slug: omnipresent-domain-security
  summary_line: no transport/DNS hardening detected
slug: omnipresent
tags:
- Company
- Human Resources
- Employment
- Payroll
- Employer of Record
- Global Employment
- Remote Work
- Compliance
- Benefits
- Acquired
- Defunct
---
