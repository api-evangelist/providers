---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: bearer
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.native.no
  baseurl_source: declared
  description: Native API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-23); not the provider's own document.
  name: Native API
  slug: native-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/native/plans/native-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/native-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/native/rules/native-rules.yml
  title: ''
  type: Spectral
  url: rules/native-rules.yml
- group: design
  href: https://artifacts.apis.io/native/json-ld/native-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/native-context.jsonld
- group: design
  href: https://artifacts.apis.io/native/vocabulary/native-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/native-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/native/data-model/native-data-model.yml
  title: ''
  type: DataModel
  url: data-model/native-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://native.no/security
- group: design
  href: https://artifacts.apis.io/native/conformance/native-conformance.yml
  title: ''
  type: Conformance
  url: conformance/native-conformance.yml
- group: agent
  href: https://artifacts.apis.io/native/llms/native-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/native-llms.txt
- group: auth
  href: https://artifacts.apis.io/native/well-known/native-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/native-app-security.txt
- group: agent
  href: https://artifacts.apis.io/native/well-known/native-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/native-well-known.yml
- group: other
  href: https://artifacts.apis.io/native/hosts/native-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/native-hosts.yml
- group: other
  href: https://artifacts.apis.io/native/vendors/native-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/native-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://native.no/terms-and-conditions
- group: operate
  title: ''
  type: StatusPage
  url: https://status.native.no/status/native
- group: auth
  title: ''
  type: Security
  url: https://native.no/security
- group: operate
  title: ''
  type: Roadmap
  url: https://native.no/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://native.no/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://native.no/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.native.no/norn/quickstart
- group: operate
  title: ''
  type: ChangeLog
  url: https://native.no/changelog
- group: company
  title: ''
  type: Blog
  url: https://native.no/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.native.no/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.native.no`
- group: auth
  href: https://artifacts.apis.io/native/security/native-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/native-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/native/security/native-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/native-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://native.no/
coverage:
  checked: '2026-12-23'
  detail: Documentation is served as HTML without a discoverable OpenAPI, AsyncAPI, GraphQL, or other machine-readable contract.
  evidence:
  - status: 200
    url: https://docs.native.no/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-23'
description: Native is an AI marketing assistant based in Oslo, Norway, helping small businesses create and publish social media posts and ads. Backed by Y Combinator, Native learns each business’s voice to automate content generation, manage ad campaigns, and streamline customer engagement, giving owners more time to focus on growth.
image: https://native.no/og/og-home.jpg
json_schemas:
- name: PostOauthTokenResponse
  property_count: 4
  slug: native-post-oauth-token-response
jsonld:
- class_count: 1
  name: Native Context
  property_count: 4
  slug: native-context
layout: provider
modified: '2026-12-23'
name: Native
nav: Providers
network: true
overview: 'Native is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Social Media, Paid Ads, Inbox, Design, and E‑commerce Integration.


  The Native catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Native''s developer surface includes pricing, getting-started guide, changelog, engineering blog, documentation, and 21 more developer resources.'
plans:
- name: Native Plans Pricing
  plan_count: 4
  slug: native-plans-pricing
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Native API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: native-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 41.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 42.9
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
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Native Domain Security
  slug: native-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: trust-center
  name: Native Trust Center
  slug: native-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: native
tags:
- Social Media
- Paid Ads
- Inbox
- Design
- E‑commerce Integration
- Small Business
website: https://native.no/
---
