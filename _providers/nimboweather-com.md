---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Nimbo Weather Agentic Access
  operation_count: 7
  slug: nimboweather-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The frames API from Nimbo Weather — 1 operation(s) for frames.
  name: Nimbo Weather Frames API
  slug: nimboweather-com-frames-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The keys API from Nimbo Weather — 1 operation(s) for keys.
  name: Nimbo Weather Keys API
  slug: nimboweather-com-keys-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The nowcast API from Nimbo Weather — 1 operation(s) for nowcast.
  name: Nimbo Weather Nowcast API
  slug: nimboweather-com-nowcast-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The status API from Nimbo Weather — 1 operation(s) for status.
  name: Nimbo Weather Status API
  slug: nimboweather-com-status-api
- baseURL: https://nimboweather.com
  baseurl_source: declared
  description: The tiles API from Nimbo Weather — 3 operation(s) for tiles.
  name: Nimbo Weather Tiles API
  slug: nimboweather-com-tiles-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/nimboweather-com/agentic-access/nimboweather-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/nimboweather-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/nimboweather-com/plans/nimboweather-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nimboweather-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/rules/nimboweather-com-rules.yml
  title: ''
  type: Spectral
  url: rules/nimboweather-com-rules.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/json-ld/nimboweather-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nimboweather-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/nimboweather-com/vocabulary/nimboweather-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nimboweather-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/data-model/nimboweather-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nimboweather-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/errors/nimboweather-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nimboweather-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nimboweather-com/conformance/nimboweather-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nimboweather-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nimboweather-com/llms/nimboweather-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nimboweather-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/nimboweather-com/well-known/nimboweather-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nimboweather-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/nimboweather-com/hosts/nimboweather-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nimboweather-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/nimboweather-com/vendors/nimboweather-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nimboweather-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/nimboweather-com/packages/nimboweather-com-packages.yml
  title: ''
  type: SDKs
  url: packages/nimboweather-com-packages.yml
- group: build
  href: https://artifacts.apis.io/nimboweather-com/packages/nimboweather-com-packages.yml
  title: ''
  type: Packages
  url: packages/nimboweather-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nimboweather
- group: auth
  href: https://artifacts.apis.io/nimboweather-com/authentication/nimboweather-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nimboweather-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/nimboweather-com/security/nimboweather-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nimboweather-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nimboweather.com
- group: docs
  title: ''
  type: Documentation
  url: https://nimboweather.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://nimboweather.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://nimboweather.com/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://nimboweather.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nimboweather.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nimboweather.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://nimboweather.com/dashboard
created: '2026-11-18'
description: Nimbo Weather delivers a minute‑by‑minute rain nowcast API for most of Europe, offering point forecasts via a simple HTTP GET that returns detailed textual descriptions and map tiles in XYZ format for the next three hours. The service includes a free tier with 20,000 calls per month, commercial plans, and guarantees no tracking, advertising, or storage of query data. It provides real‑time radar‑based precipitation data, status endpoints, and comprehensive documentation for developers.
image: https://nimboweather.com/static/og.jpg?v=d135f1ef97
json_schemas:
- name: KeyUsage
  property_count: 6
  slug: nimboweather-com-key-usage
- name: NowcastAnswer
  property_count: 18
  slug: nimboweather-com-nowcast-answer
- name: Palettes
  property_count: 5
  slug: nimboweather-com-palettes
- name: StatusAnswer
  property_count: 3
  slug: nimboweather-com-status-answer
- name: TilesIndex
  property_count: 15
  slug: nimboweather-com-tiles-index
jsonld:
- class_count: 15
  name: Nimboweather Com Context
  property_count: 67
  slug: nimboweather-com-context
layout: provider
modified: '2026-11-18'
name: Nimbo Weather
nav: Providers
network: true
overview: 'Nimbo Weather publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Frames API, Keys API, Nowcast API, and 2 more. Tagged areas include Weather, Rain, Europe, and Forecast.


  The Nimbo Weather catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nimbo Weather''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, and 20 more developer resources.'
plans:
- name: Nimbo Weather Plans Pricing
  plan_count: 3
  slug: nimboweather-com-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Nimbo Weather API Rules
  rule_count: 46
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 3
  slug: nimboweather-com-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    base: 49.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.54
  coverage:
    artifact_dirs: 20
    catalog_earned: 66.2
    catalog_earned_first_party: 12.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 65.3
    developer_ergonomics: 40.5
    discoverability: 71.4
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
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
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Nimbo Weather Authentication
  slug: nimboweather-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Nimbo Weather Domain Security
  slug: nimboweather-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: nimboweather-com
tags:
- Weather
- Rain
- Europe
- Forecast
website: https://nimboweather.com
---
