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
- group: auth
  href: https://artifacts.apis.io/parative/security/parative-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parative-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.parative.com/
- group: build
  href: https://artifacts.apis.io/parative/packages/parative-packages.yml
  title: ''
  type: Packages
  url: packages/parative-packages.yml
coverage:
  checked: '2026-08-13'
  detail: Parative's team and technology were acquired by Totango on 2024-10-22 and folded into Totango's Unison churn-intelligence line, and the company has since been fully decommissioned rather than redirected — parative.com still holds an active registration delegating to four Route 53 nameservers, but the hosted zone behind it is gone, so every host (apex, www, api, docs, developer, app) returns SERVFAIL and no HTTP connection can be opened at all; the only surviving first-party artifact is the npm package @parative/library, whose publishing stopped on 2024-08-07, ten weeks before the acquisition was announced.
  evidence:
  - status: 0
    url: https://parative.com/.well-known/agent-card.json
  - status: 0
    url: https://parative.com/openapi.json
  - status: 0
    url: https://www.parative.com/
  - status: 200
    url: https://registry.npmjs.org/@parative/library
  reason: defunct
  state: none
created: '2026-07-17'
description: 'Parative was an AI-powered customer intelligence / customer behavior platform (founded 2017, Boston, MA) that surfaced product-usage signals to define ICP fit, forecast net revenue retention, and predict churn, renewal, and expansion for go-to-market and customer success teams. It was surfaced in the API Evangelist network as a portfolio company of bain-capital-ventures (sector: ai-apps). Parative was acquired by Totango on 2024-10-22 and no longer operates independently; its domain parative.com no longer resolves (no DNS/NS records) and it exposes no reachable public API, developer portal, or documentation surface. Its product API was never public: an Amplify config embedded in the company''s own published npm package shows the backend was a private AWS AppSync GraphQL endpoint (us-west-2, Cognito User Pools auth) serving its React web client, and that endpoint no longer resolves either. One first-party artifact outlives the domain — the npm package @parative/library, the
  compiled front-end of the Parative app, last published 2024-08-07. This profile is retained as a historical company record.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/parative.png
layout: provider
modified: '2026-08-13'
name: Parative
nav: Providers
network: true
overview: Parative is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Ai Apps, Customer Intelligence, Customer Success, and Net Revenue Retention.
random_paper: 20
score:
  band: minimal
  composite: 2.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 15.1
      score: 1.9
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.84
  coverage:
    artifact_dirs: 4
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parative Domain Security
  slug: parative-domain-security
  summary_line: DNSSEC
slug: parative
tags:
- Company
- Ai Apps
- Customer Intelligence
- Customer Success
- Net Revenue Retention
- Product Usage Analytics
- Go-To-Market
website: https://www.parative.com/
---
