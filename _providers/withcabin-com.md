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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.withcabin.com
  baseurl_source: declared
  description: Cabin API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Cabin API
  slug: withcabin-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/withcabin-com/plans/withcabin-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/withcabin-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/withcabin-com/rules/withcabin-com-rules.yml
  title: ''
  type: Spectral
  url: rules/withcabin-com-rules.yml
- group: design
  href: https://artifacts.apis.io/withcabin-com/json-ld/withcabin-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/withcabin-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/withcabin-com/vocabulary/withcabin-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/withcabin-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/withcabin-com/data-model/withcabin-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/withcabin-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/withcabin-com/conformance/withcabin-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/withcabin-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/withcabin-com/llms/withcabin-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/withcabin-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/withcabin-com/well-known/withcabin-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/withcabin-com-security.txt
- group: agent
  href: https://artifacts.apis.io/withcabin-com/well-known/withcabin-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/withcabin-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/withcabin-com/hosts/withcabin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/withcabin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/withcabin-com/vendors/withcabin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/withcabin-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://withcabin.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://withcabin.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/withcabin
- group: auth
  href: https://artifacts.apis.io/withcabin-com/security/withcabin-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/withcabin-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/withcabin-com/security/withcabin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/withcabin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withcabin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.withcabin.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.withcabin.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://withcabin.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://withcabin.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withcabin.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withcabin.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.withcabin.com
- group: start
  title: ''
  type: SignUp
  url: https://withcabin.com/auth/signup
coverage:
  checked: '2026-11-28'
  detail: API spec endpoints require authentication, returning 403 Missing Authentication Token.
  evidence:
  - status: 403
    url: https://api.withcabin.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-11-28'
description: Cabin provides a privacy‑first, carbon‑conscious web analytics platform that tracks visits, traffic sources, and engagement without storing personal identifiers, cookies, or IP addresses. It complies with GDPR and CCPA by design, offering real‑time dashboards, AI‑enhanced insights, and easy integration via its API and MCP tools. The service emphasizes sustainability, low carbon impact, and transparency, positioning itself as an ethical alternative to traditional analytics solutions.
image: https://withcabin.com/withcabin.com-social.png
json_schemas:
- name: GetV1AnalyticsResponse
  property_count: 5
  slug: withcabin-com-get-v1-analytics-response
jsonld:
- class_count: 1
  name: Withcabin Com Context
  property_count: 5
  slug: withcabin-com-context
layout: provider
modified: '2026-11-28'
name: Cabin
nav: Providers
network: true
overview: 'Cabin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Privacy, Carbon-conscious, Web, and Open Source.


  The Cabin catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Cabin''s developer surface includes documentation, API reference, pricing, engineering blog, signup flow, and 20 more developer resources.'
plans:
- name: Cabin Plans Pricing
  plan_count: 3
  slug: withcabin-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Cabin API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: withcabin-com-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 36.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.66
  coverage:
    artifact_dirs: 18
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 18.6
    discoverability: 85.7
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.7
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
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Cabin Domain Security
  slug: withcabin-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Cabin Vulnerability Disclosure
  slug: withcabin-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: withcabin-com
tags:
- Analytics
- Privacy
- Carbon-conscious
- Web
- Open Source
website: https://withcabin.com/
---
