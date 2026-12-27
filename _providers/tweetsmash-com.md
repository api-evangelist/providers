---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Tweetsmash Agentic Access
  operation_count: 14
  slug: tweetsmash-com-agentic-access
  summary_line: 14 operations · 7 acting
api_count: 1
apis:
- description: Tweetsmash REST API for accessing saved X (Twitter) posts, labels, smart views and exports.
  name: Tweetsmash API
  slug: tweetsmash-api
- baseURL: https://api.tweetsmash.com/v1
  baseurl_source: declared
  description: Read the posts a user has saved.
  name: Tweetsmash Bookmarks API
  slug: tweetsmash-com-bookmarks-api
- baseURL: https://api.tweetsmash.com/v1
  baseurl_source: declared
  description: Turn a selection of saved posts into a file.
  name: Tweetsmash Exports API
  slug: tweetsmash-com-exports-api
- baseURL: https://api.tweetsmash.com/v1
  baseurl_source: declared
  description: Create, apply and remove labels.
  name: Tweetsmash Labels API
  slug: tweetsmash-com-labels-api
- baseURL: https://api.tweetsmash.com/v1
  baseurl_source: declared
  description: Saved filters over the library.
  name: Tweetsmash Smart views API
  slug: tweetsmash-com-smart-views-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/tweetsmash-com/agentic-access/tweetsmash-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tweetsmash-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/tweetsmash-com/plans/tweetsmash-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tweetsmash-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tweetsmash-com/rules/tweetsmash-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tweetsmash-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tweetsmash-com/json-ld/tweetsmash-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tweetsmash-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tweetsmash-com/vocabulary/tweetsmash-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tweetsmash-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tweetsmash-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tweetsmash-com/data-model/tweetsmash-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tweetsmash-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tweetsmash-com/conventions/tweetsmash-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tweetsmash-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tweetsmash-com/conventions/tweetsmash-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tweetsmash-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/tweetsmash-com/sandbox/tweetsmash-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/tweetsmash-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/tweetsmash-com/authentication/tweetsmash-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tweetsmash-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/tweetsmash-com/errors/tweetsmash-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tweetsmash-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tweetsmash-com/conformance/tweetsmash-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tweetsmash-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tweetsmash-com/llms/tweetsmash-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tweetsmash-com-llms.txt
- group: other
  href: https://artifacts.apis.io/tweetsmash-com/a2a/tweetsmash-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tweetsmash-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/tweetsmash-com/well-known/tweetsmash-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tweetsmash-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tweetsmash-com/hosts/tweetsmash-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tweetsmash-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tweetsmash-com/vendors/tweetsmash-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tweetsmash-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tweetsmash-com/security/tweetsmash-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tweetsmash-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tweetsmash.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.tweetsmash.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://www.tweetsmash.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tweetsmash.com/api-docs/getting-started
- group: start
  title: ''
  type: Login
  url: https://www.tweetsmash.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tweetsmash.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tweetsmash.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tweetsmash.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.tweetsmash.com/signup
- group: design
  title: ''
  type: Webhooks
  url: https://www.tweetsmash.com/api-docs/webhooks
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.tweetsmash.com/changelog
created: '2026-11-27'
description: Tweetsmash provides a platform to search, organize, and export your X (formerly Twitter) bookmarks. Users can import their Twitter bookmarks, apply AI‑generated digests, schedule deliveries, and sync the data to tools like Notion or Google Sheets. The service offers tiered pricing, a free trial, and developer resources including API documentation, SDKs, and webhook support for real‑time bookmark events.
image: https://www.tweetsmash.com/assets/og-image.png
jsonld:
- class_count: 2
  name: Tweetsmash Com Context
  property_count: 8
  slug: tweetsmash-com-context
layout: provider
modified: '2026-11-27'
name: Tweetsmash
nav: Providers
network: true
overview: 'Tweetsmash publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Bookmarks API, Exports API, Labels API, and 2 more. Tagged areas include Company, Bookmarks, XPlatform, and Artificial Intelligence.


  The Tweetsmash catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tweetsmash''s developer surface includes sandbox, authentication, API reference, getting-started guide, pricing, signup flow, changelog, and 23 more developer resources.'
plans:
- name: Tweetsmash Plans Pricing
  plan_count: 4
  slug: tweetsmash-com-plans-pricing
random_paper: 17
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Tweetsmash API Rules
  rule_count: 75
  severity_counts:
    error: 73
    hint: 0
    info: 1
    warn: 1
  slug: tweetsmash-com-rules
score:
  band: developing
  composite: 49.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.29
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 58.3
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tweetsmash Authentication
  slug: tweetsmash-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Tweetsmash Domain Security
  slug: tweetsmash-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: tweetsmash-com-export-pdf
  slug: tweetsmash-com-export-pdf
  url: https://artifacts.apis.io/tweetsmash-com/skills/tweetsmash-com-export-pdf.md
- name: tweetsmash-com-manage-labels
  slug: tweetsmash-com-manage-labels
  url: https://artifacts.apis.io/tweetsmash-com/skills/tweetsmash-com-manage-labels.md
slug: tweetsmash-com
tags:
- Company
- Bookmarks
- XPlatform
- Artificial Intelligence
website: https://www.tweetsmash.com/
---
