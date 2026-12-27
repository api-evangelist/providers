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
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://usewait.com
  baseurl_source: declared
  description: UseWait API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: UseWait API
  slug: usewait-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/usewait-com/plans/usewait-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/usewait-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/usewait-com/rules/usewait-com-rules.yml
  title: ''
  type: Spectral
  url: rules/usewait-com-rules.yml
- group: design
  href: https://artifacts.apis.io/usewait-com/json-ld/usewait-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/usewait-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/usewait-com/vocabulary/usewait-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/usewait-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/usewait-com/data-model/usewait-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/usewait-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/usewait-com/authentication/usewait-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/usewait-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/usewait-com/conformance/usewait-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/usewait-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/usewait-com/llms/usewait-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/usewait-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/usewait-com/well-known/usewait-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/usewait-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/usewait-com/hosts/usewait-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/usewait-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/usewait-com/vendors/usewait-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/usewait-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://usewait.com/terms
- group: operate
  title: ''
  type: Support
  url: https://usewait.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://usewait.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.usewait.com/pricing
- group: start
  title: ''
  type: Login
  url: https://usewait.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://usewait.com/developers
- group: company
  title: ''
  type: Blog
  url: https://usewait.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.usewait.com/reference/page-code
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.usewait.com/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.usewait.com/
- group: auth
  href: https://artifacts.apis.io/usewait-com/security/usewait-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/usewait-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://usewait.com/
created: '2026-11-27'
description: UseWait provides an AI‑powered waitlist and early‑access page builder for product launches. It lets agents create waitlist pages, custom domains, referral programs, and email confirmations via API calls, eliminating manual dashboard steps. The platform offers a free tier with optional paid licensing for each waitlist, hosted on Cloudflare edge, and includes a full MCP tool for seamless integration.
image: https://cdn.ogimagen.com/613736d8-f6fa-40fe-8c41-5130a31aa00e/a67200a7-6a02-47bf-9706-f3557f6f3b21/og.jpg
json_schemas:
- name: PatchApiV1EmailTemplatesRequest
  property_count: 1
  slug: usewait-com-patch-api-v1-email-templates-request
- name: PatchApiV1WaitlistsRequest
  property_count: 1
  slug: usewait-com-patch-api-v1-waitlists-request
- name: PostApiV1WaitlistsAcmeRoboticsDatabaseRequest
  property_count: 3
  slug: usewait-com-post-api-v1-waitlists-acme-robotics-database-request
- name: PutApiV1WaitlistsAcmeRoboticsTurnstileRequest
  property_count: 2
  slug: usewait-com-put-api-v1-waitlists-acme-robotics-turnstile-request
jsonld:
- class_count: 4
  name: Usewait Com Context
  property_count: 7
  slug: usewait-com-context
layout: provider
modified: '2026-11-27'
name: UseWait
nav: Providers
network: true
overview: 'UseWait is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Waitlist Software, AI Page Builder, Cloudflare, and Developer Tools.


  The UseWait catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UseWait''s developer surface includes authentication, support, pricing, engineering blog, API reference, getting-started guide, documentation, and 16 more developer resources.'
plans:
- name: UseWait Plans Pricing
  plan_count: 2
  slug: usewait-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: UseWait API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: usewait-com-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.44
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 37.4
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
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: UseWait Authentication
  slug: usewait-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: UseWait Domain Security
  slug: usewait-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: usewait-com
tags:
- Waitlist Software
- AI Page Builder
- Cloudflare
- Developer Tools
website: https://usewait.com/
---
