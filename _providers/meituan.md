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
  band: agent-aware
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: APIs for merchants, delivery/logistics, and local services integration, documented on the Meituan Technical Service Cooperation Center.
  name: Meituan Partner API
  slug: meituan-partner-api
- baseURL: https://api-open-cater.meituan.com
  baseurl_source: declared
  description: Meituan API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-14); not the provider's own document.
  name: Meituan API
  slug: meituan-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/meituan/rules/meituan-rules.yml
  title: ''
  type: Spectral
  url: rules/meituan-rules.yml
- group: design
  href: https://artifacts.apis.io/meituan/vocabulary/meituan-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/meituan-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/meituan/conformance/meituan-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meituan-conformance.yml
- group: other
  href: https://artifacts.apis.io/meituan/hosts/meituan-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meituan-hosts.yml
- group: build
  href: https://artifacts.apis.io/meituan/integrations/meituan-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/meituan-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/meituan/packages/meituan-packages.yml
  title: ''
  type: SDKs
  url: packages/meituan-packages.yml
- group: build
  href: https://artifacts.apis.io/meituan/packages/meituan-packages.yml
  title: ''
  type: Packages
  url: packages/meituan-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/meituan
- group: auth
  href: https://artifacts.apis.io/meituan/security/meituan-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meituan-domain-security.yml
- group: start
  title: Meituan Technical Service Cooperation Center
  type: DeveloperPortal
  url: https://developer.meituan.com
- group: company
  title: ''
  type: Website
  url: https://meituan.com
coverage:
  checked: '2026-12-12'
  detail: APIs are partner‑gated; documentation requires a business partnership and no public OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://developer.meituan.com
  reason: auth-required
  state: gated
created: '2026-07-17'
description: Meituan (美团) is a Chinese technology-retail company operating one of the world's largest on-demand local-services and food-delivery super-apps. Its platform spans restaurant food delivery, in-store dining and group buying (Dianping), grocery and instant retail, hotel and travel booking, bike and moped sharing, and payments. Meituan runs a partner/developer cooperation center exposing merchant, delivery/logistics, and local-services integration APIs to business partners; these are partner-gated and documented in Chinese, with no public OpenAPI specification, SDK registry, or self-serve developer signup surfaced at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meituan.png
layout: provider
modified: '2026-07-20'
name: Meituan
nav: Providers
network: true
overview: 'Meituan is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Food Delivery, Local Services, and E-Commerce.


  The Meituan catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 63
  extends:
  - spectral:oas
  name: Meituan API Rules
  rule_count: 22
  severity_counts:
    error: 20
    hint: 0
    info: 1
    warn: 1
  slug: meituan-rules
score:
  band: emerging
  composite: 14.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.85
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - china
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - greater-china
  previous_composite: 14.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meituan/meituan-2026-08-07T172447.png
security:
- kind: domain-security
  name: Meituan Domain Security
  slug: meituan-domain-security
  summary_line: TLSv1.2 · DMARC
slug: meituan
tags:
- Company
- Technology
- Food Delivery
- Local Services
- E-Commerce
- Super App
- Logistics
- China
- Restaurant
website: https://meituan.com
---
