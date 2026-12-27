---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Kpler Agentic Access
  operation_count: 4
  slug: kpler-agentic-access
  summary_line: 4 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api-lng.kpler.com
  baseurl_source: declared
  description: Kpler Direct Access API for the LNG platform, serving LNG and natural gas market and operations data - cargo trades and flows, liquefaction and regasification installations, LNG storage inventories, p
  name: Kpler LNG API
  slug: kpler-lng-api
- description: MarineTraffic data services API (property of Kpler) for real-time and historical vessel tracking - current vessel positions and fleet positions, historical vessel tracks, port calls and berth calls, e
  name: MarineTraffic API
  slug: marinetraffic-api
- description: GraphQL API for vessel intelligence on 220,000+ vessels - technical particulars, dimensions, and capacity plus six levels of ownership (beneficial owner, registered owner, commercial manager, operator
  name: MarineTraffic Vessels API
  slug: marinetraffic-vessels-api
- description: Global vessel-position data feed launched September 2025 (replacing MarineTraffic AIS and the acquired Spire Maritime feeds) combining terrestrial, satellite, and roaming AIS from a 9,000+ station net
  name: Kpler AIS Data Feed
  slug: kpler-ais-data-feed
- baseURL: https://api.kpler.com
  baseurl_source: declared
  description: Flows and other aggregated series.
  name: Kpler Aggregations API
  slug: kpler-aggregations-api
- baseURL: https://api.kpler.com
  baseurl_source: declared
  description: The Authentication API from Kpler — 1 operation(s) for authentication.
  name: Kpler Authentication API
  slug: kpler-authentication-api
- baseURL: https://api.kpler.com
  baseurl_source: declared
  description: Trades, vessels, and other observed fact data.
  name: Kpler Facts API
  slug: kpler-facts-api
artifact_total: 18
asyncapis:
- description: ''
  name: Kpler Webhooks
  slug: kpler-webhooks
collections:
- collection_type: open
  name: Kpler Direct Access Aggregations API
  slug: open-kpler-aggregations-api
- collection_type: open
  name: Kpler Direct Access Aggregations Authentication API
  slug: open-kpler-authentication-api
- collection_type: open
  name: Kpler Direct Access Aggregations Facts API
  slug: open-kpler-facts-api
common:
- group: design
  href: https://artifacts.apis.io/kpler/asyncapi/kpler-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/kpler-webhooks.yml
- group: operate
  title: ''
  type: Support
  url: https://help.kpler.com/en/
- group: design
  href: https://artifacts.apis.io/kpler/rules/kpler-rules.yml
  title: ''
  type: Spectral
  url: rules/kpler-rules.yml
- group: design
  href: https://artifacts.apis.io/kpler/vocabulary/kpler-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kpler-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/kpler/changelog/kpler-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kpler-changelog.yml
- group: design
  href: https://artifacts.apis.io/kpler/errors/kpler-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kpler-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kpler/conformance/kpler-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kpler-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kpler/llms/kpler-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kpler-llms.txt
- group: auth
  href: https://artifacts.apis.io/kpler/well-known/kpler-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/kpler-help-security.txt
- group: agent
  href: https://artifacts.apis.io/kpler/well-known/kpler-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kpler-well-known.yml
- group: other
  href: https://artifacts.apis.io/kpler/hosts/kpler-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kpler-hosts.yml
- group: build
  href: https://artifacts.apis.io/kpler/integrations/kpler-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kpler-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kpler/vendors/kpler-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kpler-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kpler.com/company/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.kpler.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.kpler.com/internal/pricing-calculator
- group: start
  title: ''
  type: GettingStarted
  url: https://help.kpler.com/en/collections/2042998-getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Kpler
- group: agent
  href: https://artifacts.apis.io/kpler/agentic-access/kpler-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kpler-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/kpler/security/kpler-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kpler-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/kpler/authentication/kpler-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kpler-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.kpler.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kpler
- group: docs
  title: ''
  type: Documentation
  url: https://developers.kpler.com/
- group: build
  title: ''
  type: SDK
  url: https://python-sdk.dev.kpler.com/
- group: build
  title: ''
  type: PostmanPublicWorkspace
  url: https://www.postman.com/kplerdev
- group: commercial
  href: https://artifacts.apis.io/kpler/plans/kpler-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kpler-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://www.kpler.com/resources/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.kpler.com/
- group: commercial
  title: ''
  type: Privacy
  url: https://www.kpler.com/company/privacy
- group: operate
  href: https://artifacts.apis.io/kpler/rate-limits/kpler-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kpler-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kpler/finops/kpler-finops.yml
  title: ''
  type: FinOps
  url: finops/kpler-finops.yml
created: '2026-07-11'
description: Kpler is a commodities intelligence and maritime data platform that tracks cargoes, vessels, and trade flows across oil, refined products, LNG, LPG, and dry bulk markets. Kpler owns MarineTraffic and FleetMon (acquired 2023) and acquired Spire's maritime AIS business (2025), giving it one of the largest terrestrial and satellite AIS vessel tracking networks in the world. Its Direct Access REST APIs deliver trades, flows, vessels, port calls, freight metrics, and inventories per commodity platform, while MarineTraffic APIs deliver live vessel positions, port calls, voyages, and vessel particulars. API access is customer-gated behind an enterprise subscription, but the documentation, Python SDK, and endpoint surface are publicly published.
finops:
- has_sources: true
  method: generated
  name: Kpler Finops
  primary_unit: ''
  service_category: Analytics and Market Data
  slug: kpler-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kpler.png
layout: provider
modified: '2026-07-11'
name: Kpler
nav: Providers
network: true
overview: 'Kpler publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including LNG API, Aggregations API, Authentication API, and 4 more. Tagged areas include Vessel Tracking, Maritime, Commodities, Supply Chain, and AIS.


  The Kpler catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Kpler''s developer surface includes support, changelog, pricing, getting-started guide, authentication, documentation, SDKs, and 25 more developer resources.'
plans:
- name: Kpler Plans Pricing
  plan_count: 3
  slug: kpler-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 4
  name: Kpler Rate Limits
  slug: kpler-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Kpler API Rules
  rule_count: 52
  severity_counts:
    error: 47
    hint: 0
    info: 3
    warn: 2
  slug: kpler-rules
score:
  band: developing
  composite: 48.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 13.2
      score: 21.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 48.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.92
  coverage:
    artifact_dirs: 27
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 56.1
    developer_ergonomics: 47.7
    discoverability: 83.9
    operational_transparency: 57.1
  previous_composite: 48.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kpler/kpler-2026-07-25T224256.png
security:
- kind: authentication
  name: Kpler Authentication
  slug: kpler-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Kpler Domain Security
  slug: kpler-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kpler
tags:
- Vessel Tracking
- Maritime
- Commodities
- Supply Chain
- AIS
- Trade Flows
- Shipping
- Energy
website: https://www.kpler.com
---
