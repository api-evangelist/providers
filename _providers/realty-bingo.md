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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Realty.Bingo Agentic Access
  operation_count: 6
  slug: realty-bingo-agentic-access
  summary_line: 6 operations
api_count: 1
apis:
- baseURL: https://realty.bingo/api/v1
  baseurl_source: declared
  description: The Alerts API from Realty.Bingo — 1 operation(s) for alerts.
  name: Realty.Bingo Alerts API
  slug: realty-bingo-alerts-api
- baseURL: https://realty.bingo/api/v1
  baseurl_source: declared
  description: The Brief API from Realty.Bingo — 1 operation(s) for brief.
  name: Realty.Bingo Brief API
  slug: realty-bingo-brief-api
- baseURL: https://realty.bingo/api/v1
  baseurl_source: declared
  description: The History API from Realty.Bingo — 1 operation(s) for history.
  name: Realty.Bingo History API
  slug: realty-bingo-history-api
- baseURL: https://realty.bingo/api/v1
  baseurl_source: declared
  description: The Property API from Realty.Bingo — 1 operation(s) for property.
  name: Realty.Bingo Property API
  slug: realty-bingo-property-api
- baseURL: https://realty.bingo/api/v1
  baseurl_source: declared
  description: The Search API from Realty.Bingo — 1 operation(s) for search.
  name: Realty.Bingo Search API
  slug: realty-bingo-search-api
- baseURL: https://realty.bingo/api/v1
  baseurl_source: declared
  description: The Watchlists API from Realty.Bingo — 1 operation(s) for watchlists.
  name: Realty.Bingo Watchlists API
  slug: realty-bingo-watchlists-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/realty-bingo/capabilities/realty-bingo-capability-edges.yml
  title: Realty.Bingo Business Capability Map
  type: CapabilityMap
  url: capabilities/realty-bingo-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/realty-bingo/agentic-access/realty-bingo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/realty-bingo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/realty-bingo/rules/realty-bingo-rules.yml
  title: ''
  type: Spectral
  url: rules/realty-bingo-rules.yml
- group: auth
  href: https://artifacts.apis.io/realty-bingo/security/realty-bingo-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/realty-bingo-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/realty-bingo/errors/realty-bingo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/realty-bingo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/realty-bingo/conformance/realty-bingo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realty-bingo-conformance.yml
- group: other
  href: https://artifacts.apis.io/realty-bingo/hosts/realty-bingo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realty-bingo-hosts.yml
- group: other
  href: https://artifacts.apis.io/realty-bingo/vendors/realty-bingo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realty-bingo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/realty-bingo/authentication/realty-bingo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realty-bingo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/realty-bingo/security/realty-bingo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/realty-bingo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/realty-bingo/security/realty-bingo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/realty-bingo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/realty-bingo/security/realty-bingo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realty-bingo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realty.bingo/
created: '2026-11-22'
description: Realty.Bingo watches U.S. homes for sale and rent daily, notifying users via text when a property matches their preferences. The service leverages AI to understand user criteria and provides real-time alerts, aiming to simplify the home‑search process.
layout: provider
modified: '2026-11-22'
name: Realty.Bingo
nav: Providers
network: true
overview: 'Realty.Bingo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Alerts API, Brief API, History API, and 3 more. Tagged areas include Real Estate, Artificial Intelligence, Notification, Home Search, and Property Alerts.


  The Realty.Bingo catalog on APIs.io includes 1 Spectral governance ruleset.


  Realty.Bingo''s developer surface includes authentication and 12 more developer resources.'
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Realty.Bingo API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: realty-bingo-rules
score:
  band: thin
  composite: 27.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.66
      facet: regulatory
      mean: 15.1
      score: 26.2
      weight: 0.15
    base: 25.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.26
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 18.2
    contract_quality: 49.3
    developer_ergonomics: 11.6
    discoverability: 62.5
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Realty.Bingo Authentication
  slug: realty-bingo-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Realty.Bingo Domain Security
  slug: realty-bingo-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Realty.Bingo Vulnerability Disclosure
  slug: realty-bingo-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Realty.Bingo Trust Center
  slug: realty-bingo-trust-center
  summary_line: trust center published
slug: realty-bingo
tags:
- Real Estate
- Artificial Intelligence
- Notification
- Home Search
- Property Alerts
website: https://realty.bingo/
---
