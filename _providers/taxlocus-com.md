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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: TaxLocus Agentic Access
  operation_count: 29
  slug: taxlocus-com-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.taxlocus.com
  baseurl_source: declared
  description: Every change to TaxLocus's rates and taxability rules, from append-only logs kept at least seven years.
  name: TaxLocus Change history API
  slug: taxlocus-com-change-history-api
- baseURL: https://api.taxlocus.com
  baseurl_source: declared
  description: Filing calendars and taxability.
  name: TaxLocus Compliance API
  slug: taxlocus-com-compliance-api
- baseURL: https://api.taxlocus.com
  baseurl_source: declared
  description: 'Lookups TaxLocus could not fully place (the `exception_id` on a lookup or cart answer): what the research found about the address and the rate.'
  name: TaxLocus Lookup exceptions API
  slug: taxlocus-com-lookup-exceptions-api
- baseURL: https://api.taxlocus.com
  baseurl_source: declared
  description: Economic-nexus checks and tracking.
  name: TaxLocus Nexus API
  slug: taxlocus-com-nexus-api
- baseURL: https://api.taxlocus.com
  baseurl_source: declared
  description: Unauthenticated, IP-rate-limited.
  name: TaxLocus Public API
  slug: taxlocus-com-public-api
- baseURL: https://api.taxlocus.com
  baseurl_source: declared
  description: Rate lookup and cart tax calculation.
  name: TaxLocus Rates API
  slug: taxlocus-com-rates-api
- baseURL: https://api.taxlocus.com
  baseurl_source: declared
  description: Health and service metadata.
  name: TaxLocus System API
  slug: taxlocus-com-system-api
- baseURL: https://api.taxlocus.com
  baseurl_source: declared
  description: Outbound webhook registration.
  name: TaxLocus Webhooks API
  slug: taxlocus-com-webhooks-api
- baseURL: https://api.taxlocus.com
  baseurl_source: declared
  description: 'Stored requests and responses for audit: fetch what TaxLocus answered, check it against the hashes written at the time, and replay it against today''s corpus.'
  name: TaxLocus Workpapers API
  slug: taxlocus-com-workpapers-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/taxlocus-com/capabilities/taxlocus-com-capability-edges.yml
  title: TaxLocus Business Capability Map
  type: CapabilityMap
  url: capabilities/taxlocus-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taxlocus-com/agentic-access/taxlocus-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taxlocus-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/taxlocus-com/rules/taxlocus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/taxlocus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/taxlocus-com/vocabulary/taxlocus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taxlocus-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/taxlocus-com/changelog/taxlocus-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taxlocus-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/taxlocus-com/conventions/taxlocus-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/taxlocus-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/taxlocus-com/conventions/taxlocus-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/taxlocus-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/taxlocus-com/errors/taxlocus-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/taxlocus-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/taxlocus-com/conformance/taxlocus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taxlocus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taxlocus-com/well-known/taxlocus-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taxlocus-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/taxlocus-com/hosts/taxlocus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taxlocus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/taxlocus-com/vendors/taxlocus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taxlocus-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://taxlocus.com/status
- group: start
  title: ''
  type: Login
  url: https://taxlocus.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://taxlocus.com/release-notes
- group: auth
  href: https://artifacts.apis.io/taxlocus-com/authentication/taxlocus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taxlocus-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/taxlocus-com/security/taxlocus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taxlocus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taxlocus.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.taxlocus.com/docs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taxlocus.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taxlocus.com/privacy
- group: company
  title: ''
  type: About
  url: https://taxlocus.com/about
- group: operate
  title: ''
  type: Roadmap
  url: https://taxlocus.com/roadmap
- group: operate
  title: ''
  type: Support
  url: https://taxlocus.com/kb
- group: auth
  title: ''
  type: Trust
  url: https://taxlocus.com/trust
- group: other
  title: ''
  type: OpenData
  url: https://taxlocus.com/open-data
created: '2026-11-25'
description: TaxLocus provides an open, citation‑backed US sales‑tax dataset and a REST API that lets developers lookup rates, economic‑nexus status, taxability, and filing calendars across all 46 US jurisdictions. The service unifies public Department of Revenue data, updates weekly, and offers free tier access with transparent pricing for higher volumes. It aims to help online sellers, SaaS businesses, and accountants comply with state tax laws without costly proprietary tools.
image: https://taxlocus.com/opengraph-image?7b28330cf6adad50
layout: provider
modified: '2026-11-25'
name: TaxLocus
nav: Providers
network: true
overview: 'TaxLocus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Change history API, Compliance API, Lookup exceptions API, and 6 more. Tagged areas include Sales Tax, nexus tracking, Integration, and Open Data.


  The TaxLocus catalog on APIs.io includes 1 Spectral governance ruleset.


  TaxLocus'' developer surface includes changelog, authentication, API reference, support, and 22 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: TaxLocus API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 8
  slug: taxlocus-com-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.5
      facet: regulatory
      mean: 13.3
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.56
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 54.5
    developer_ergonomics: 23.3
    discoverability: 57.1
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TaxLocus Authentication
  slug: taxlocus-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: TaxLocus Domain Security
  slug: taxlocus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: taxlocus-com
tags:
- Sales Tax
- nexus tracking
- Integration
- Open Data
website: https://taxlocus.com/
---
