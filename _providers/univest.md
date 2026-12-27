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
- description: Univest provides advisory and investment services via a developer portal at dev.univest.in. The portal offers documentation but no public machine‑readable API contract was found.
  name: Univest API
  slug: univest-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/univest/llms/univest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/univest-llms.txt
- group: other
  href: https://artifacts.apis.io/univest/hosts/univest-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/univest-hosts.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.univest.in/
- group: auth
  href: https://artifacts.apis.io/univest/security/univest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/univest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://univest.in
- group: docs
  title: ''
  type: APIReference
  url: https://api.univest.in
- group: operate
  title: ''
  type: Support
  url: https://univest.in/help-support
- group: company
  title: ''
  type: Blog
  url: https://univest.in/blogs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://univest.in/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://storage.googleapis.com/production-univest/pn_images/1769591104711_Other%20Important%20Terms.pdf
coverage:
  checked: '2026-12-25'
  detail: Documentation is publicly accessible but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec could be retrieved.
  evidence:
  - status: 404
    url: https://dev.univest.in/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: 'Univest: Stock Advisory & Investment by SEBI‑registered analysts offering free trade ideas, brokerage‑free plans, and AI‑powered portfolio tools. The platform provides advisory services for stocks, futures, commodities, and mutual funds, with one‑tap order execution, personalized recommendations, and compliance with Indian securities regulations. It targets Indian investors seeking low‑cost, data‑driven trading solutions and includes educational blogs, webinars, and a mobile app for iOS and Android.'
image: https://assets.univest.in/website-assets/UnivestLogo.jpg
layout: provider
modified: '2026-12-24'
name: Univest
nav: Providers
network: true
overview: 'Univest is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Investment, Stock Advisory, SEBI, and India.


  Univest''s developer surface includes API reference, support, engineering blog, and 7 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 13.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Univest Domain Security
  slug: univest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: univest
tags:
- Finance
- Investment
- Stock Advisory
- SEBI
- India
website: https://univest.in
---
