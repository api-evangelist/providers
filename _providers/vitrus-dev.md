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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
  score: 38.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Vitrus Agentic Access
  operation_count: 14
  slug: vitrus-dev-agentic-access
  summary_line: 14 operations · 3 acting
api_count: 1
apis:
- baseURL: https://app.vitrus.dev/app
  baseurl_source: declared
  description: Who you are and what you may see.
  name: Vitrus Account API
  slug: vitrus-dev-account-api
- baseURL: https://app.vitrus.dev/app
  baseurl_source: declared
  description: Reads. Session cookie required; every site id passes the ACL first.
  name: Vitrus Analytics API
  slug: vitrus-dev-analytics-api
- baseURL: https://app.vitrus.dev/app
  baseurl_source: declared
  description: What the browser script sends. No authentication; quota applies.
  name: Vitrus Ingest API
  slug: vitrus-dev-ingest-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/vitrus-dev/capabilities/vitrus-dev-capability-edges.yml
  title: Vitrus Business Capability Map
  type: CapabilityMap
  url: capabilities/vitrus-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/vitrus-dev/agentic-access/vitrus-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vitrus-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/vitrus-dev/plans/vitrus-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vitrus-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vitrus-dev/rules/vitrus-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/vitrus-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/vitrus-dev/json-ld/vitrus-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vitrus-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/vitrus-dev/vocabulary/vitrus-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vitrus-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vitrus-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vitrus-dev/data-model/vitrus-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vitrus-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vitrus-dev/changelog/vitrus-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vitrus-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/vitrus-dev/errors/vitrus-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vitrus-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vitrus-dev/conformance/vitrus-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vitrus-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vitrus-dev/llms/vitrus-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vitrus-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/vitrus-dev/well-known/vitrus-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vitrus-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/vitrus-dev/hosts/vitrus-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vitrus-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/vitrus-dev/vendors/vitrus-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vitrus-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/vitrus-dev/packages/vitrus-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/vitrus-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/vitrus-dev/packages/vitrus-dev-packages.yml
  title: ''
  type: Packages
  url: packages/vitrus-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vitrus.dev/terms
- group: auth
  title: ''
  type: Security
  url: https://vitrus.dev/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vitrus.dev/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vitrus.dev/use-cases/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://vitrus.dev/changelog
- group: auth
  href: https://artifacts.apis.io/vitrus-dev/authentication/vitrus-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vitrus-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vitrus-dev/security/vitrus-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vitrus-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vitrus.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://vitrus.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://vitrus.dev/docs/api
- group: commercial
  title: ''
  type: Pricing
  url: https://vitrus.dev/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://vitrus.dev/docs/install
- group: operate
  title: ''
  type: Support
  url: https://vitrus.dev/docs/faq
created: '2026-11-28'
description: Vitrus provides open-source analytics for mobile and web applications, offering features such as heatmaps, AI‑driven traffic analysis, user portfolio dashboards, and a proof layer for data verification. It supports Swift and Flutter SDKs, self‑hosting, and integrates with AI agents via an MCP server, enabling developers to query analytics and receive receipts. The platform targets founders, SaaS startups, content sites, e‑commerce businesses, and agencies looking to understand user behavior and improve conversion.
jsonld:
- class_count: 1
  name: Vitrus Dev Context
  property_count: 11
  slug: vitrus-dev-context
layout: provider
modified: '2026-11-28'
name: Vitrus
nav: Providers
network: true
overview: 'Vitrus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Account API, Analytics API, and Ingest API. Tagged areas include Analytics, Open Source, Mobile, Web, and Artificial Intelligence.


  The Vitrus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Vitrus'' developer surface includes changelog, authentication, documentation, API reference, pricing, getting-started guide, support, and 23 more developer resources.'
plans:
- name: Vitrus Plans Pricing
  plan_count: 5
  slug: vitrus-dev-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Vitrus API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: vitrus-dev-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.13
      facet: regulatory
      mean: 15.1
      score: 22.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.81
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 58.0
    developer_ergonomics: 66.7
    discoverability: 69.6
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vitrus Authentication
  slug: vitrus-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Vitrus Domain Security
  slug: vitrus-dev-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: vitruss-dev-main
  slug: vitrus-dev-main
  url: https://artifacts.apis.io/vitrus-dev/skills/vitrus-dev-main.md
slug: vitrus-dev
tags:
- Analytics
- Open Source
- Mobile
- Web
- Artificial Intelligence
website: https://vitrus.dev/
---
