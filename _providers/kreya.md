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
  band: agent-aware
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Kreya is a GUI client for gRPC and REST APIs with innovative features for environments, authorizations, and more.
  name: Kreya
  slug: kreya
- description: Kreya API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Kreya API
  slug: kreya-api
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/kreya/rules/kreya-rules.yml
  title: ''
  type: Spectral
  url: rules/kreya-rules.yml
- group: design
  href: https://artifacts.apis.io/kreya/vocabulary/kreya-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/kreya-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/kreya/conformance/kreya-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kreya-conformance.yml
- group: docs
  title: ''
  type: Documentation
  url: https://kreya.app/docs/faq/
- group: operate
  href: https://artifacts.apis.io/kreya/changelog/kreya-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/kreya-changelog.yml
- group: auth
  href: https://artifacts.apis.io/kreya/authentication/kreya-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kreya-authentication.yml
- group: agent
  href: https://artifacts.apis.io/kreya/llms/kreya-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kreya-llms.txt
- group: agent
  href: https://artifacts.apis.io/kreya/well-known/kreya-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kreya-well-known.yml
- group: other
  href: https://artifacts.apis.io/kreya/hosts/kreya-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kreya-hosts.yml
- group: build
  href: https://artifacts.apis.io/kreya/integrations/kreya-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/kreya-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/kreya/vendors/kreya-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kreya-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kreya.app/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kreya.app/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://kreya.app/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://kreya.app/docs/release-notes/
- group: docs
  title: ''
  type: APIReference
  url: https://kreya.app/docs/scripting-and-tests/invoker-scripts/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://kreya.app/docs/getting-started
- group: commercial
  href: https://artifacts.apis.io/kreya/plans/kreya-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/kreya-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/kreya/rate-limits/kreya-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/kreya-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/kreya/finops/kreya-finops.yml
  title: ''
  type: FinOps
  url: finops/kreya-finops.yml
- group: auth
  href: https://artifacts.apis.io/kreya/security/kreya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kreya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kreya.app/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/riok/Kreya
- group: company
  title: ''
  type: Blog
  url: https://kreya.app/blog/
- group: agent
  title: ''
  type: LlmsText
  url: https://kreya.app/llms.txt
coverage:
  checked: '2026-12-09'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://kreya.app/docs/scripting-and-tests/invoker-scripts/api-reference.md
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-16'
description: Kreya is a privacy‑first desktop client that lets developers explore, test, and automate APIs built with gRPC, REST, GraphQL, WebSocket, and Server‑Sent Events. It stores all request definitions and test scripts in git‑diffable files, making version control and code review straightforward. The tool supports full gRPC streaming modes, flexible environment configurations, automated snapshot testing, and scripting capabilities, helping teams ensure API reliability and consistency across development cycles.
finops:
- has_sources: false
  method: generated
  name: Kreya Finops
  primary_unit: request
  service_category: API
  slug: kreya-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/kreya.png
layout: provider
modified: '2026-04-28'
name: Kreya
nav: Providers
network: true
overview: 'Kreya is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Client, Developer Tools, gRPC, REST, and GraphQL.


  The Kreya catalog on APIs.io includes 1 Spectral governance ruleset.


  Kreya''s developer surface includes documentation, changelog, authentication, pricing, API reference, getting-started guide, engineering blog, and 18 more developer resources.'
plans:
- name: Kreya Plans Pricing
  plan_count: 3
  slug: kreya-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Kreya Rate Limits
  slug: kreya-rate-limits
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Kreya API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: kreya-rules
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 28.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.25
  coverage:
    artifact_dirs: 22
    catalog_earned: 43.8
    catalog_earned_first_party: 0.0
    catalog_gap: 71.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 29.2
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
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kreya/kreya-2026-06-20T184156.png
security:
- kind: authentication
  name: Kreya Authentication
  slug: kreya-authentication
  summary_line: 9 schemes
- kind: domain-security
  name: Kreya Domain Security
  slug: kreya-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kreya
tags:
- API Client
- Developer Tools
- gRPC
- REST
- GraphQL
website: https://kreya.app/
---
