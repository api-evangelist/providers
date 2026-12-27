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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 2
  name: Liminal Agentic Access
  operation_count: 7
  slug: liminal-agentic-access
  summary_line: 7 operations · 2 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://status.liminal.co
  baseurl_source: declared
  description: The History API from Liminal, for history.
  name: Liminal History API
  slug: liminal-history-api
- baseURL: https://status.liminal.co
  baseurl_source: declared
  description: The Probe Config API from Liminal, for probe config.
  name: Liminal Probe Config API
  slug: liminal-probe-config-api
- baseURL: https://status.liminal.co
  baseurl_source: declared
  description: The Service Levels API from Liminal, for service levels.
  name: Liminal Service Levels API
  slug: liminal-service-levels-api
- baseURL: https://status.liminal.co
  baseurl_source: declared
  description: The Services API from Liminal, for services.
  name: Liminal Services API
  slug: liminal-services-api
- baseURL: https://status.liminal.co
  baseurl_source: declared
  description: The Thresholds API from Liminal, for thresholds.
  name: Liminal Thresholds API
  slug: liminal-thresholds-api
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/liminal/agentic-access/liminal-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/liminal-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/liminal/rules/liminal-rules.yml
  title: ''
  type: Spectral
  url: rules/liminal-rules.yml
- group: operate
  href: https://artifacts.apis.io/liminal/changelog/liminal-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/liminal-changelog.yml
- group: design
  href: https://artifacts.apis.io/liminal/errors/liminal-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/liminal-problem-types.yml
- group: design
  href: https://artifacts.apis.io/liminal/conformance/liminal-conformance.yml
  title: ''
  type: Conformance
  url: conformance/liminal-conformance.yml
- group: agent
  href: https://artifacts.apis.io/liminal/llms/liminal-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/liminal-llms.txt
- group: auth
  href: https://artifacts.apis.io/liminal/well-known/liminal-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/liminal-api-security.txt
- group: agent
  href: https://artifacts.apis.io/liminal/well-known/liminal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/liminal-well-known.yml
- group: other
  href: https://artifacts.apis.io/liminal/hosts/liminal-hosts.yml
  title: ''
  type: Hosts
  url: hosts/liminal-hosts.yml
- group: other
  href: https://artifacts.apis.io/liminal/vendors/liminal-vendors.yml
  title: ''
  type: Vendors
  url: vendors/liminal-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liminal.co/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://liminal.co/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.liminal.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liminal.co/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://liminal.co/company/newsroom
- group: operate
  title: ''
  type: ChangeLog
  url: https://liminal.co/release-notes/
- group: auth
  href: https://artifacts.apis.io/liminal/authentication/liminal-authentication.yml
  title: ''
  type: Authentication
  url: authentication/liminal-authentication.yml
- group: auth
  href: https://artifacts.apis.io/liminal/security/liminal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/liminal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://liminal.co/
- group: docs
  title: ''
  type: Documentation
  url: https://liminal.co/platform/
created: '2026-12-05'
description: Liminal is a commercial intelligence company that aggregates buyer evidence, practitioner interviews, expert reviews, and market signals to provide actionable insights for identity, fraud, financial crime, cybersecurity, and payments. Headquartered in New York City, Liminal offers a platform with modules for strategy, market monitoring, roadmap validation, and competitive intelligence, serving enterprises to make data‑driven decisions.
image: https://liminal.co/wp-content/uploads/2026/10/liminal-1024x538.webp
layout: provider
modified: '2026-12-05'
name: Liminal
nav: Providers
network: true
overview: 'Liminal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including History API, Probe Config API, Service Levels API, and 2 more. Tagged areas include Company, Intelligence, Data, Analytics, and Fraud Prevention.


  The Liminal catalog on APIs.io includes 1 Spectral governance ruleset.


  Liminal''s developer surface includes changelog, support, authentication, documentation, and 16 more developer resources.'
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Liminal API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: liminal-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.08
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 52.7
    developer_ergonomics: 25.6
    discoverability: 85.7
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/liminal/liminal-2026-12-08T224735.png
security:
- kind: authentication
  name: Liminal Authentication
  slug: liminal-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Liminal Domain Security
  slug: liminal-domain-security
  summary_line: TLSv1.3 · DMARC
slug: liminal
tags:
- Company
- Intelligence
- Data
- Analytics
- Fraud Prevention
website: https://liminal.co/
---
