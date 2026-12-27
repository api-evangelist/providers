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
    operation_distinctiveness: distinct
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Proxyman is a modern, native macOS app for HTTP/HTTPS debugging proxy with advanced features for API development and testing.
  name: Proxyman
  slug: proxyman
- baseURL: https://proxyman.io
  baseurl_source: declared
  description: Proxyman API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-19); not the provider's own document.
  name: Proxyman API
  slug: proxyman-api
artifact_total: 7
common:
- group: design
  href: https://artifacts.apis.io/proxyman/rules/proxyman-rules.yml
  title: ''
  type: Spectral
  url: rules/proxyman-rules.yml
- group: design
  href: https://artifacts.apis.io/proxyman/vocabulary/proxyman-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/proxyman-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/proxyman/changelog/proxyman-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/proxyman-changelog.yml
- group: design
  href: https://artifacts.apis.io/proxyman/conformance/proxyman-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proxyman-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proxyman/llms/proxyman-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxyman-llms.txt
- group: other
  href: https://artifacts.apis.io/proxyman/hosts/proxyman-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proxyman-hosts.yml
- group: build
  href: https://artifacts.apis.io/proxyman/integrations/proxyman-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proxyman-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/proxyman/vendors/proxyman-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proxyman-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proxyman.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proxyman.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://proxyman.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://proxyman.com/docs/automatic-setup/automatic-setup
- group: commercial
  href: https://artifacts.apis.io/proxyman/plans/proxyman-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxyman-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/proxyman/rate-limits/proxyman-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proxyman-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proxyman/finops/proxyman-finops.yml
  title: ''
  type: FinOps
  url: finops/proxyman-finops.yml
- group: auth
  href: https://artifacts.apis.io/proxyman/security/proxyman-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxyman-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/proxyman
- group: company
  title: ''
  type: Website
  url: https://proxyman.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.proxyman.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nicklama
- group: company
  title: ''
  type: Blog
  url: https://proxyman.com/rss.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://proxyman.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://proxyman.com/support
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://proxyman.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-27'
description: Proxyman is a modern, native macOS application that functions as an HTTP/HTTPS debugging proxy. It offers advanced features for API development and testing across multiple platforms, including macOS, iOS, Android, Windows, and Linux. The tool provides SSL proxying, traffic capture, request/response inspection, scripting capabilities, and integration with development workflows, helping developers diagnose network issues, test APIs, and improve application performance.
finops:
- has_sources: false
  method: generated
  name: Proxyman Finops
  primary_unit: request
  service_category: API
  slug: proxyman-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/proxyman.png
layout: provider
modified: '2026-04-28'
name: Proxyman
nav: Providers
network: true
overview: 'Proxyman is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Debugging Proxy, Proxy, HTTP, API Development, and Network Debugging.


  The Proxyman catalog on APIs.io includes 1 Spectral governance ruleset.


  Proxyman''s developer surface includes changelog, getting-started guide, documentation, engineering blog, pricing, support, and 17 more developer resources.'
plans:
- name: Proxyman Plans Pricing
  plan_count: 3
  slug: proxyman-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Proxyman Rate Limits
  slug: proxyman-rate-limits
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Proxyman API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: proxyman-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 25.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.05
  coverage:
    artifact_dirs: 21
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 15.2
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 12.2
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 9.8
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
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/proxyman/proxyman-2026-06-20T192227.png
security:
- kind: domain-security
  name: Proxyman Domain Security
  slug: proxyman-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: proxyman
tags:
- Debugging Proxy
- Proxy
- HTTP
- API Development
- Network Debugging
website: https://proxyman.io/
---
