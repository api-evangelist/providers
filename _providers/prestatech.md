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
api_count: 1
apis:
- description: API for Prestatech platform providing cash‑flow analytics and credit scoring.
  name: Prestatech Platform API
  slug: prestatech-platform-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/prestatech/authentication/prestatech-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prestatech-authentication.yml
- group: agent
  href: https://artifacts.apis.io/prestatech/llms/prestatech-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/prestatech-llms.txt
- group: other
  href: https://artifacts.apis.io/prestatech/hosts/prestatech-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/prestatech-hosts.yml
- group: build
  href: https://artifacts.apis.io/prestatech/packages/prestatech-packages.yml
  title: ''
  type: SDKs
  url: packages/prestatech-packages.yml
- group: build
  href: https://artifacts.apis.io/prestatech/packages/prestatech-packages.yml
  title: ''
  type: Packages
  url: packages/prestatech-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.prestatech.com/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.prestatech.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.prestatech.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://api-doc.prestatech.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://api-doc.prestatech.com/api/blob-image/openapi/v1.6.9/api-references/getting-started-guides/prestatech-platform-api-client.postman_collection.json
- group: docs
  title: ''
  type: Documentation
  url: https://api-doc.prestatech.com/
- group: auth
  href: https://artifacts.apis.io/prestatech/security/prestatech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prestatech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.prestatech.com
coverage:
  checked: '2026-12-20'
  detail: Provider docs list an API base URL but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract is publicly available.
  evidence:
  - status: 200
    url: https://api-doc.prestatech.com/reference/doc-engine-documents-parsing-only
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Prestatech provides cash‑flow analytics and AI‑driven credit scoring solutions for banks. By reading live bank account data alongside traditional bureau information, its platform claims to increase loan approvals by 11 % and reduce credit losses by 34 % over a year. The service targets financial institutions seeking to modernize underwriting with real‑time transaction insights and advanced machine‑learning models, offering dashboards, APIs, and integration tools to embed risk analytics into existing workflows. Prestatech positions itself as a fintech innovator focused on improving credit access while managing risk.
image: https://cdn.sanity.io/images/ik845i18/staging/1369c36d3bcd1562a402e7ae9b6d909c826cb9c8-1200x630.png
layout: provider
modified: '2026-12-19'
name: Prestatech
nav: Providers
network: true
overview: 'Prestatech is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fintech, Credit Scoring, Artificial Intelligence, Banking Analytics, and Cash Flow.


  Prestatech''s developer surface includes authentication, engineering blog, API reference, getting-started guide, documentation, and 8 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 20.4
      score: 10.8
      weight: 0.15
    base: 20.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.04
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 10.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Prestatech Authentication
  slug: prestatech-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Prestatech Domain Security
  slug: prestatech-domain-security
  summary_line: TLSv1.3
slug: prestatech
tags:
- Fintech
- Credit Scoring
- Artificial Intelligence
- Banking Analytics
- Cash Flow
- Company
website: https://www.prestatech.com
---
