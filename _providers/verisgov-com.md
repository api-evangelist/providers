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
    dynamic_client_registration: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: VerisGov Agentic Access
  operation_count: 23
  slug: verisgov-com-agentic-access
  summary_line: 23 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Account API from VerisGov, for account.
  name: VerisGov Account API
  slug: verisgov-com-account-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Admin API from VerisGov, for admin.
  name: VerisGov Admin API
  slug: verisgov-com-admin-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Billing API from VerisGov, for billing.
  name: VerisGov Billing API
  slug: verisgov-com-billing-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Catalog API from VerisGov, for catalog.
  name: VerisGov Catalog API
  slug: verisgov-com-catalog-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Changes API from VerisGov, for changes.
  name: VerisGov Changes API
  slug: verisgov-com-changes-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Deadlines API from VerisGov, for deadlines.
  name: VerisGov Deadlines API
  slug: verisgov-com-deadlines-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Freshness API from VerisGov, for freshness.
  name: VerisGov Freshness API
  slug: verisgov-com-freshness-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Landscape API from VerisGov, for landscape.
  name: VerisGov Landscape API
  slug: verisgov-com-landscape-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Rhtp API from VerisGov, for rhtp.
  name: VerisGov Rhtp API
  slug: verisgov-com-rhtp-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Rollup API from VerisGov, for rollup.
  name: VerisGov Rollup API
  slug: verisgov-com-rollup-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Search API from VerisGov, for search.
  name: VerisGov Search API
  slug: verisgov-com-search-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Status API from VerisGov, for status.
  name: VerisGov Status API
  slug: verisgov-com-status-api
- baseURL: https://api.verisgov.com
  baseurl_source: declared
  description: The Verify API from VerisGov, for verify.
  name: VerisGov Verify API
  slug: verisgov-com-verify-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/verisgov-com/capabilities/verisgov-com-capability-edges.yml
  title: VerisGov Business Capability Map
  type: CapabilityMap
  url: capabilities/verisgov-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/verisgov-com/agentic-access/verisgov-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/verisgov-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/verisgov-com/rules/verisgov-com-rules.yml
  title: ''
  type: Spectral
  url: rules/verisgov-com-rules.yml
- group: auth
  href: https://artifacts.apis.io/verisgov-com/security/verisgov-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/verisgov-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/verisgov-com/errors/verisgov-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/verisgov-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/verisgov-com/conformance/verisgov-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/verisgov-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/verisgov-com/llms/verisgov-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verisgov-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/verisgov-com/well-known/verisgov-com-verisgov-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verisgov-com-verisgov-security.txt
- group: auth
  href: https://artifacts.apis.io/verisgov-com/well-known/verisgov-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/verisgov-com-security.txt
- group: agent
  href: https://artifacts.apis.io/verisgov-com/well-known/verisgov-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verisgov-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/verisgov-com/hosts/verisgov-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/verisgov-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/verisgov-com/vendors/verisgov-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/verisgov-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verisgov.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.verisgov.com/programs/registered-apprenticeship
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verisgov.com/privacy
- group: auth
  href: https://artifacts.apis.io/verisgov-com/authentication/verisgov-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/verisgov-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/verisgov-com/security/verisgov-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/verisgov-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/verisgov-com/security/verisgov-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verisgov-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verisgov.com/
created: '2026-11-27'
description: VerisGov provides a verified intelligence engine for public sector data, aggregating government programs, reports, dashboards, and software into source‑pinned, provenance‑sealed products. It continuously ingests .gov data, verifies facts against original sources, and delivers navigators, dashboards, reports, datasets, APIs, and software builds for innovators, vendors, agencies, and investors.
image: https://www.verisgov.com/og.png
layout: provider
modified: '2026-11-27'
name: VerisGov
nav: Providers
network: true
overview: 'VerisGov publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Admin API, Billing API, and 10 more. Tagged areas include Government, Data, Intelligence, Public Sector, and Veris Gov.


  The VerisGov catalog on APIs.io includes 1 Spectral governance ruleset.


  VerisGov''s developer surface includes signup flow, authentication, and 17 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: VerisGov API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: verisgov-com-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 13.3
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.11
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 50.7
    developer_ergonomics: 11.6
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: VerisGov Authentication
  slug: verisgov-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VerisGov Domain Security
  slug: verisgov-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: VerisGov Vulnerability Disclosure
  slug: verisgov-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: verisgov-com
tags:
- Government
- Data
- Intelligence
- Public Sector
- Veris Gov
website: https://verisgov.com/
---
