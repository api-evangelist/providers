---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: NAV (Norwegian Labour and Welfare Administration) Agentic Access
  operation_count: 3
  slug: nav-no-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://pam-stilling-feed.nav.no/
  baseurl_source: declared
  description: The Feed API from NAV (Norwegian Labour and Welfare Administration) — 3 operation(s) for feed.
  name: NAV (Norwegian Labour and Welfare Administration) Feed API
  slug: nav-no-feed-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/nav-no/capabilities/nav-no-capability-edges.yml
  title: NAV (Norwegian Labour and Welfare Administration) Business Capability Map
  type: CapabilityMap
  url: capabilities/nav-no-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/nav-no/agentic-access/nav-no-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nav-no-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nav-no/plans/nav-no-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nav-no-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nav-no/rules/nav-no-rules.yml
  title: ''
  type: Spectral
  url: rules/nav-no-rules.yml
- group: design
  href: https://artifacts.apis.io/nav-no/json-ld/nav-no-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nav-no-context.jsonld
- group: design
  href: https://artifacts.apis.io/nav-no/vocabulary/nav-no-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nav-no-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nav-no/data-model/nav-no-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nav-no-data-model.yml
- group: design
  href: https://artifacts.apis.io/nav-no/conventions/nav-no-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nav-no-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nav-no/security/nav-no-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/nav-no-vulnerability-disclosure.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://github.com/navikt/pam-public-feed
- group: design
  href: https://artifacts.apis.io/nav-no/lifecycle/nav-no-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/nav-no-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/nav-no/errors/nav-no-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nav-no-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nav-no/conformance/nav-no-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nav-no-conformance.yml
- group: auth
  href: https://artifacts.apis.io/nav-no/well-known/nav-no-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nav-no-security.txt
- group: agent
  href: https://artifacts.apis.io/nav-no/well-known/nav-no-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nav-no-well-known.yml
- group: other
  href: https://artifacts.apis.io/nav-no/hosts/nav-no-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nav-no-hosts.yml
- group: auth
  href: https://artifacts.apis.io/nav-no/authentication/nav-no-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nav-no-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nav-no/security/nav-no-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nav-no-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nav-no/security/nav-no-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nav-no-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nav.no
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/navikt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nav.no/personvern
- group: start
  title: ''
  type: Login
  url: https://login.nav.no/oauth2/login
- group: operate
  title: ''
  type: Support
  url: https://www.nav.no/kontaktoss
created: '2026-11-10'
description: NAV (Arbeids- og velferdsetaten, the Norwegian Labour and Welfare Administration) is the Norwegian public agency that administers unemployment, pensions, sickness and family benefits and helps people into work. Through Arbeidsplassen.no it publishes a free job vacancy feed API (pam-stilling-feed) covering most publicly advertised vacancies in Norway, documented with an OpenAPI 3.1 contract and authenticated with a signed JWT bearer token.
image: https://www.nav.no/favicon.ico
json_schemas:
- name: FeedEntryContent
  property_count: 4
  slug: nav-no-feed-entry-content
- name: Feed
  property_count: 9
  slug: nav-no-feed
jsonld:
- class_count: 10
  name: Nav No Context
  property_count: 54
  slug: nav-no-context
layout: provider
modified: '2026-11-10'
name: NAV (Norwegian Labour and Welfare Administration)
nav: Providers
network: true
overview: 'NAV (Norwegian Labour and Welfare Administration) publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Feed API. Tagged areas include Company, Government, Employment, Job Vacancies, and Public Sector.


  The NAV (Norwegian Labour and Welfare Administration) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NAV (Norwegian Labour and Welfare Administration)''s developer surface includes authentication, support, and 22 more developer resources.'
plans:
- name: NAV (Norwegian Labour and Welfare Administration) Plans Pricing
  plan_count: 1
  slug: nav-no-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: NAV (Norwegian Labour and Welfare Administration) Rate Limits
  slug: nav-no-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: NAV (Norwegian Labour and Welfare Administration) API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: nav-no-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.81
      facet: regulatory
      mean: 13.3
      score: 32.0
      weight: 0.15
    base: 47.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.52
  coverage:
    artifact_dirs: 24
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 32.6
    discoverability: 76.8
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: NAV (Norwegian Labour and Welfare Administration) Authentication
  slug: nav-no-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: NAV (Norwegian Labour and Welfare Administration) Domain Security
  slug: nav-no-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: NAV (Norwegian Labour and Welfare Administration) Vulnerability Disclosure
  slug: nav-no-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nav-no
tags:
- Company
- Government
- Employment
- Job Vacancies
- Public Sector
- Norway
- Welfare
website: https://www.nav.no
---
