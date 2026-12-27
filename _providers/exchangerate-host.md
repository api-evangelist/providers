---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
- description: Free foreign exchange & crypto rates API
  name: Exchangerate.host
  slug: exchangeratehost
- description: Exchangerate.host API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: Exchangerate.host API
  slug: exchangerate-host-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/exchangerate-host/plans/exchangerate-host-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exchangerate-host-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-host/rules/exchangerate-host-rules.yml
  title: ''
  type: Spectral
  url: rules/exchangerate-host-rules.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-host/vocabulary/exchangerate-host-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exchangerate-host-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/exchangerate-host/conformance/exchangerate-host-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exchangerate-host-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exchangerate-host/llms/exchangerate-host-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exchangerate-host-llms.txt
- group: other
  href: https://artifacts.apis.io/exchangerate-host/hosts/exchangerate-host-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/exchangerate-host-hosts.yml
- group: build
  href: https://artifacts.apis.io/exchangerate-host/integrations/exchangerate-host-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/exchangerate-host-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/exchangerate-host/vendors/exchangerate-host-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/exchangerate-host-vendors.yml
- group: build
  href: https://artifacts.apis.io/exchangerate-host/packages/exchangerate-host-packages.yml
  title: ''
  type: SDKs
  url: packages/exchangerate-host-packages.yml
- group: build
  href: https://artifacts.apis.io/exchangerate-host/packages/exchangerate-host-packages.yml
  title: ''
  type: Packages
  url: packages/exchangerate-host-packages.yml
- group: start
  title: ''
  type: Login
  url: https://exchangerate.host/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/apilayer/
- group: auth
  href: https://artifacts.apis.io/exchangerate-host/security/exchangerate-host-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exchangerate-host-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exchangerate.host
- group: docs
  title: ''
  type: Documentation
  url: https://docs.apilayer.com/exchangerate/docs/api-documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://exchangerate.host/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ideracorp.com/legal/APILayer#tabs-2
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ideracorp.com/Legal/PrivacyPolicy
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
coverage:
  checked: '2026-12-21'
  detail: OpenAPI spec endpoint returned 401 Unauthorized, indicating authentication is required.
  evidence:
  - status: 401
    url: https://api.exchangerate.host/openapi.json
  reason: auth-required
  state: gated
created: '2026-05-28'
description: Exchangerate.host provides a free, real-time and historical foreign exchange and precious metals rates API. It offers reliable, accurate currency conversion data without requiring an API key, supporting JSON responses for easy integration into applications, services, and financial tools. The service is open and unrestricted, making it suitable for developers, analysts, and businesses needing up-to-date exchange information.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exchangerate-host.png
layout: provider
modified: '2026-05-28'
name: Exchangerate.host
nav: Providers
network: true
overview: 'Exchangerate.host is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Foreign Exchange, Public APIs, Exchange Rates, Currency Conversion, and Precious Metals.


  The Exchangerate.host catalog on APIs.io includes 1 Spectral governance ruleset.


  Exchangerate.host''s developer surface includes documentation, pricing, and 17 more developer resources.'
plans:
- name: Exchangerate.host Plans Pricing
  plan_count: 5
  slug: exchangerate-host-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Exchangerate.host API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: exchangerate-host-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 27.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.01
  coverage:
    artifact_dirs: 17
    catalog_earned: 49.8
    catalog_earned_first_party: 12.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 23.3
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 4.8
  previous_composite: 4.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exchangerate-host/exchangerate-host-2026-06-20T180924.png
security:
- kind: domain-security
  name: Exchangerate.host Domain Security
  slug: exchangerate-host-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: exchangerate-host
tags:
- Foreign Exchange
- Public APIs
- Exchange Rates
- Currency Conversion
- Precious Metals
website: https://exchangerate.host
---
