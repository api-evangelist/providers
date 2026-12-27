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
    agent_skills: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Schedurly Agentic Access
  operation_count: 16
  slug: schedurly-agentic-access
  summary_line: 16 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.schedurly.com/v1
  baseurl_source: declared
  description: The plan and permissions behind your API key.
  name: Schedurly Account API
  slug: schedurly-account-api
- baseURL: https://api.schedurly.com/v1
  baseurl_source: declared
  description: Connected social accounts, what each one supports, and their analytics.
  name: Schedurly Channels API
  slug: schedurly-channels-api
- baseURL: https://api.schedurly.com/v1
  baseurl_source: declared
  description: Upload images and videos to your library and list what is there.
  name: Schedurly Media API
  slug: schedurly-media-api
- baseURL: https://api.schedurly.com/v1
  baseurl_source: declared
  description: Drafts, scheduled posts and publishing results.
  name: Schedurly Posts API
  slug: schedurly-posts-api
- baseURL: https://api.schedurly.com/v1
  baseurl_source: declared
  description: Get notified when a post publishes or fails.
  name: Schedurly Webhooks API
  slug: schedurly-webhooks-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/schedurly/agentic-access/schedurly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/schedurly-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/schedurly/plans/schedurly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/schedurly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/schedurly/rules/schedurly-rules.yml
  title: ''
  type: Spectral
  url: rules/schedurly-rules.yml
- group: design
  href: https://artifacts.apis.io/schedurly/json-ld/schedurly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/schedurly-context.jsonld
- group: design
  href: https://artifacts.apis.io/schedurly/vocabulary/schedurly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/schedurly-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/schedurly/data-model/schedurly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/schedurly-data-model.yml
- group: design
  href: https://artifacts.apis.io/schedurly/conventions/schedurly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/schedurly-conventions.yml
- group: design
  href: https://artifacts.apis.io/schedurly/conventions/schedurly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/schedurly-conventions.yml
- group: auth
  href: https://artifacts.apis.io/schedurly/security/schedurly-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/schedurly-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/schedurly/errors/schedurly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/schedurly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/schedurly/conformance/schedurly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/schedurly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/schedurly/llms/schedurly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/schedurly-llms.txt
- group: auth
  href: https://artifacts.apis.io/schedurly/well-known/schedurly-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/schedurly-security.txt
- group: agent
  href: https://artifacts.apis.io/schedurly/well-known/schedurly-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/schedurly-well-known.yml
- group: other
  href: https://artifacts.apis.io/schedurly/hosts/schedurly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/schedurly-hosts.yml
- group: other
  href: https://artifacts.apis.io/schedurly/vendors/schedurly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/schedurly-vendors.yml
- group: build
  href: https://artifacts.apis.io/schedurly/packages/schedurly-packages.yml
  title: ''
  type: SDKs
  url: packages/schedurly-packages.yml
- group: build
  href: https://artifacts.apis.io/schedurly/packages/schedurly-packages.yml
  title: ''
  type: Packages
  url: packages/schedurly-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://schedurly.com/terms
- group: operate
  title: ''
  type: Support
  url: https://schedurly.com/app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://schedurly.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://schedurly.com/pricing
- group: start
  title: ''
  type: Login
  url: https://schedurly.com/auth/login
- group: company
  title: ''
  type: Blog
  url: https://schedurly.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://schedurly.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://schedurly.com/docs/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/schedurly
- group: auth
  href: https://artifacts.apis.io/schedurly/authentication/schedurly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/schedurly-authentication.yml
- group: auth
  href: https://artifacts.apis.io/schedurly/security/schedurly-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/schedurly-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/schedurly/security/schedurly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/schedurly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://schedurly.com
- group: docs
  title: ''
  type: Documentation
  url: https://schedurly.com/docs/api
created: '2026-12-14'
description: Schedurly provides a social media scheduling platform that enables AI agents to write, schedule, and publish posts across 22 channels, including Instagram, TikTok, YouTube, Facebook, LinkedIn, X, Threads, Pinterest, Bluesky, and Google Business Profile. It is designed for brands, agencies, and businesses that want to automate content creation and maintain a unified publishing calendar. Users can connect accounts, use a REST API, or integrate with tools like Zapier and n8n to manage multi‑platform posting.
image: https://schedurly.com/og-image.png
json_schemas:
- name: Result
  property_count: 0
  slug: schedurly-result
jsonld:
- class_count: 1
  name: Schedurly Context
  property_count: 1
  slug: schedurly-context
layout: provider
modified: '2026-12-14'
name: Schedurly
nav: Providers
network: true
overview: 'Schedurly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Channels API, Media API, and 2 more. Tagged areas include Social Media Scheduling, AI Agents, Marketing Automation, Multi-Platform Publishing, and REST API.


  The Schedurly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Schedurly''s developer surface includes support, pricing, engineering blog, getting-started guide, API reference, authentication, documentation, and 25 more developer resources.'
plans:
- name: Schedurly Plans Pricing
  plan_count: 3
  slug: schedurly-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Schedurly API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: schedurly-rules
score:
  band: developing
  composite: 53.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.49
  coverage:
    artifact_dirs: 21
    catalog_earned: 65.2
    catalog_earned_first_party: 12.0
    catalog_gap: 49.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 62.4
    developer_ergonomics: 53.5
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Schedurly Authentication
  slug: schedurly-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Schedurly Domain Security
  slug: schedurly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Schedurly Vulnerability Disclosure
  slug: schedurly-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: schedurly
tags:
- Social Media Scheduling
- AI Agents
- Marketing Automation
- Multi-Platform Publishing
- REST API
- Integration
- Agency Tools
website: https://schedurly.com
---
