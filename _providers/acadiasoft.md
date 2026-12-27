---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  title: London Stock Exchange Group
  type: ParentCompany
  url: https://apis.io/providers/london-stock-exchange-group/
- group: auth
  href: https://artifacts.apis.io/acadiasoft/security/acadiasoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acadiasoft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lseg.com/en/post-trade/solutions/acadia
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AcadiaSoft
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/AcadiaSoft/simm-lib
- group: build
  href: https://artifacts.apis.io/acadiasoft/packages/acadiasoft-packages.yml
  title: ''
  type: Packages
  url: packages/acadiasoft-packages.yml
- group: design
  href: https://artifacts.apis.io/acadiasoft/conformance/acadiasoft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acadiasoft-conformance.yml
- group: design
  href: https://artifacts.apis.io/acadiasoft/lifecycle/acadiasoft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/acadiasoft-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/acadiasoft/changelog/acadiasoft-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/acadiasoft-changelog.yml
- group: agent
  href: https://artifacts.apis.io/acadiasoft/llms/acadiasoft-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acadiasoft-llms.txt
- group: commercial
  href: https://artifacts.apis.io/acadiasoft/plans/acadiasoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/acadiasoft-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/acadiasoft/rate-limits/acadiasoft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/acadiasoft-rate-limits.yml
coverage:
  checked: '2026-09-06'
  detail: Acadia's entire product documentation set lives on an Atlassian Confluence instance at portal.acadiasoft.com whose every anonymous request 302s to an OAuth2 authorization endpoint with realm=docportal, and whose own OpenID/RFC 8414 discovery documents return 401 — so the direct API its factsheets advertise has no publicly readable contract, reference or limits.
  evidence:
  - status: 302
    url: https://portal.acadiasoft.com/
  - status: 401
    url: https://portal.acadiasoft.com/identity/.well-known/openid-configuration
  - status: 301
    url: https://acadia.inc/openapi.json
  - status: 200
    url: https://www.lseg.com/en/post-trade/solutions/streamline/margin-manager
  reason: customer-only-docs
  state: gated
created: '2026-09-06'
description: 'Acadia, founded in 2009 as AcadiaSoft, provides risk, margin and collateral management services to the global uncleared OTC derivatives market and now operates as part of LSEG Post Trade following LSEG''s December 2022 acquisition. Its AcadiaPlus platform — Agreement Manager, Margin Manager, Collateral Manager, IM Exposure Manager, Payments Manager, Settlement Manager and Relay, alongside the Risk Suite analytics services — connects more than 2,000 market participants for initial-margin calculation, margin-call messaging, reconciliation, dispute resolution and settlement. Acadia''s own factsheets state its applications are reachable by web user interface, direct API and SFTP, but that interface is delivered under customer contract: the product documentation portal is authenticated and no public specification is published. The company''s one public machine-readable artifact is simm-lib, an MIT-licensed Java implementation of the ISDA SIMM initial-margin model.'
image: https://avatars.githubusercontent.com/u/30508839?v=4
layout: provider
modified: '2026-09-06'
name: Acadia
nav: Providers
network: true
overview: 'Acadia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Capital Markets, Derivatives, and Risk Management.


  Acadia''s developer surface includes changelog and 11 more developer resources.'
plans:
- name: Acadia Plans Pricing
  plan_count: 0
  slug: acadiasoft-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Acadia Rate Limits
  slug: acadiasoft-rate-limits
score:
  band: minimal
  composite: 9.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.17
      facet: regulatory
      mean: 20.6
      score: 12.8
      weight: 0.15
    base: 10.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.02
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 19.0
  previous_composite: 9.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/acadiasoft/acadiasoft-2026-10-11T092458.png
security:
- kind: domain-security
  name: Acadia Domain Security
  slug: acadiasoft-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: acadiasoft
tags:
- Company
- Financial Services
- Capital Markets
- Derivatives
- Risk Management
- Collateral Management
- Margin
- Post-Trade
- Regulatory Compliance
website: https://www.lseg.com/en/post-trade/solutions/acadia
---
