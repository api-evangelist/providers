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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://api.askattest.com
  baseurl_source: declared
  description: The Studies API from Attest — 1 operation(s) for studies.
  name: Attest Studies API
  slug: attest-studies-api
- baseURL: https://api.askattest.com
  baseurl_source: declared
  description: The Study API from Attest — 1 operation(s) for study.
  name: Attest Study API
  slug: attest-study-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/attest/mcp/attest-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/attest-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/attest/plans/attest-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/attest-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.askattest.com/blog/feed/
- group: design
  href: https://artifacts.apis.io/attest/rules/attest-rules.yml
  title: ''
  type: Spectral
  url: rules/attest-rules.yml
- group: auth
  href: https://artifacts.apis.io/attest/authentication/attest-authentication.yml
  title: ''
  type: Authentication
  url: authentication/attest-authentication.yml
- group: design
  href: https://artifacts.apis.io/attest/conformance/attest-conformance.yml
  title: ''
  type: Conformance
  url: conformance/attest-conformance.yml
- group: agent
  href: https://artifacts.apis.io/attest/llms/attest-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/attest-llms.txt
- group: auth
  href: https://artifacts.apis.io/attest/well-known/attest-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/attest-help-security.txt
- group: agent
  href: https://artifacts.apis.io/attest/well-known/attest-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/attest-well-known.yml
- group: other
  href: https://artifacts.apis.io/attest/hosts/attest-hosts.yml
  title: ''
  type: Hosts
  url: hosts/attest-hosts.yml
- group: other
  href: https://artifacts.apis.io/attest/vendors/attest-vendors.yml
  title: ''
  type: Vendors
  url: vendors/attest-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://help.askattest.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.askattest.com/legal/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.askattest.com/press
- group: docs
  title: ''
  type: APIReference
  url: https://developers.askattest.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://help.askattest.com/en/articles/3494059-getting-started-with-your-first-survey
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.attest.com/reference/getstudystructure
- group: auth
  href: https://artifacts.apis.io/attest/security/attest-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attest-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.askattest.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.askattest.com/platform-features
- group: commercial
  title: ''
  type: Pricing
  url: https://www.askattest.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.askattest.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.askattest.com/legal/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.askattest.com/legal/privacy-policy
- group: other
  href: https://artifacts.apis.io/attest/privacy/attest-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/attest-privacy-policy.yml
coverage:
  checked: 2026-09-26
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found after probing common spec endpoints.
  evidence:
  - status: 404
    url: https://api.askattest.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-26'
description: Attest provides an AI‑powered consumer insights platform that helps B2C brands understand market trends, test concepts, and measure campaign performance. Their solution combines data quality, research tools, and analytics to enable product development, brand tracking, and advertising effectiveness across multiple industries.
finops:
- has_sources: true
  method: derived
  name: Attest Finops
  primary_unit: ''
  service_category: ''
  slug: attest-finops
  template: true
image: https://emx2zzfzxax.exactdn.com/wp-content/uploads/2026/06/attest-open-graph.png?strip=all
layout: provider
modified: '2026-10-06'
name: Attest
nav: Providers
network: true
overview: 'Attest is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Studies API and Study API. Tagged areas include Artificial Intelligence, Consumer Insights, Market Research, Consumer, and Analytics.


  The Attest catalog on APIs.io includes 1 Spectral governance ruleset.


  Attest''s developer surface includes authentication, support, API reference, getting-started guide, documentation, pricing, engineering blog, and 18 more developer resources.'
plans:
- name: Attest Plans Pricing
  plan_count: 4
  slug: attest-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Attest API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: attest-rules
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 36.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.86
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 18.2
    contract_quality: 15.6
    developer_ergonomics: 47.7
    discoverability: 86.7
    operational_transparency: 9.5
  previous_composite: 37.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/attest/attest-2026-10-11T100803.png
security:
- kind: authentication
  name: Attest Authentication
  slug: attest-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Attest Domain Security
  slug: attest-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: attest
tags:
- Artificial Intelligence
- Consumer Insights
- Market Research
- Consumer
- Analytics
website: https://www.askattest.com/
---
