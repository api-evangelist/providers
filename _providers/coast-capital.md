---
access_model:
  confidence: high
  label: No public API · Aggregator-mediated data access only
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - website
  - research
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/coast-capital/hosts/coast-capital-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/coast-capital-hosts.yml
- group: build
  href: https://artifacts.apis.io/coast-capital/integrations/coast-capital-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/coast-capital-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/coast-capital/vendors/coast-capital-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/coast-capital-vendors.yml
- group: auth
  href: https://artifacts.apis.io/coast-capital/security/coast-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coast-capital-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/coast-capital/well-known/coast-capital-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coast-capital-well-known.yml
- group: auth
  href: https://artifacts.apis.io/coast-capital/authentication/coast-capital-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coast-capital-authentication.yml
- group: auth
  href: https://artifacts.apis.io/coast-capital/scopes/coast-capital-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/coast-capital-scopes.yml
- group: design
  href: https://artifacts.apis.io/coast-capital/conformance/coast-capital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/coast-capital-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://www.coastcapitalsavings.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.coastcapitalsavings.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/coast-capital-savings
- group: company
  title: ''
  type: Blog
  url: https://blog.coastcapitalsavings.com/
coverage:
  checked: '2026-12-22'
  detail: No public developer portal or API documentation is available; the website is for sale.
  evidence:
  - status: 200
    url: https://www.coastcapital.com
  reason: no-developer-program
  state: none
created: '2026-07-23'
description: 'Coast Capital Savings is a member-owned financial co-operative headquartered in Surrey, British Columbia, serving over 600,000 members across roughly 45 branches. On November 1, 2018 it became Canada''s first British Columbia-based federal credit union (regulated federally rather than provincially), and in May 2026 it completed a merger with Prospera Credit Union. With approximately $21.9 billion CAD in total assets it is one of Canada''s largest credit unions. As a cooperative credit union rather than a Schedule I/II bank, Coast Capital operates within Canada''s voluntary and still-fragmented open-finance landscape: the federal Consumer-Driven Banking (open banking) framework legislated under Budget 2024 and the Fall Economic Statement 2024, with the Financial Consumer Agency of Canada (FCAC) as overseer, is not yet operational. Coast Capital publishes NO public first-party developer portal or documented API; consumer financial-data access today is aggregator-mediated (e.g.
  Plaid) via screen-scraping/credential-based connections rather than a first-party API.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-23'
name: Coast Capital Savings
nav: Providers
network: true
overview: 'Coast Capital Savings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Services, Banking, Canada, Credit Union, and Cooperative.


  Coast Capital Savings'' developer surface includes authentication, engineering blog, and 10 more developer resources.'
random_paper: 37
scopes:
- name: Coast Capital Savings Scopes
  scope_count: 2
  slug: coast-capital-scopes
  summary_line: 2 scopes · authorizationCode
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 20.4
      score: 24.2
      weight: 0.15
    base: 12.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.79
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 8.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/coast-capital/coast-capital-2026-07-25T205833.png
security:
- kind: authentication
  name: Coast Capital Savings Authentication
  slug: coast-capital-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Coast Capital Savings Domain Security
  slug: coast-capital-domain-security
  summary_line: TLSv1.3 · DMARC
slug: coast-capital
tags:
- Financial Services
- Banking
- Canada
- Credit Union
- Cooperative
- Consumer-Driven Banking
website: https://www.coastcapitalsavings.com/
---
