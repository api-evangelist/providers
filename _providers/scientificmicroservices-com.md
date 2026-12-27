---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/scientificmicroservices-com/authentication/scientificmicroservices-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scientificmicroservices-com-authentication.yml
- group: other
  href: https://artifacts.apis.io/scientificmicroservices-com/hosts/scientificmicroservices-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scientificmicroservices-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/scientificmicroservices-com/security/scientificmicroservices-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scientificmicroservices-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scientificmicroservices.com/
- group: docs
  title: ''
  type: Documentation
  url: https://scientificmicroservices.com/library/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://scientificmicroservices.com/library/docs/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://scientificmicroservices.com/request_key.html
- group: company
  title: ''
  type: Blog
  url: https://scientificmicroservices.com/blog-articles/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scientificmicroservices.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scientificmicroservices.com/privacy.html
coverage:
  checked: '2026-11-24'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found; attempts to fetch OpenAPI at the API host returned 401.
  evidence:
  - status: 401
    url: https://api.scientificmicroservices.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Scientific Microservices provides fast, reliable analysis tools that make scientific methods easy to integrate into projects. Their platform offers a toolbox of data engineering and statistical analysis services, accessible via API endpoints, spreadsheet integrations, and language-specific packages for R and Python. Users can obtain free keys for limited usage or subscribe for higher request volumes, with support for academic and professional teams. The company emphasizes peer‑reviewed methods, transparent data handling, and a commitment to helping researchers and developers obtain trustworthy results.
layout: provider
modified: '2026-11-23'
name: Scientific Microservices
nav: Providers
network: true
overview: 'Scientific Microservices is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Science, Analytics, and Tools.


  Scientific Microservices'' developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, and 5 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 15.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.2
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 35.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Scientific Microservices Authentication
  slug: scientificmicroservices-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Scientific Microservices Domain Security
  slug: scientificmicroservices-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: scientificmicroservices-com
tags:
- Company
- Data Science
- Analytics
- Tools
website: https://scientificmicroservices.com/
---
