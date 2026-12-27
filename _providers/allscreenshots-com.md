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
    agent_card: flavored
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: allscreenshots-com Agentic Access
  operation_count: 2
  slug: allscreenshots-com-agentic-access
  summary_line: 2 operations · 2 acting
api_count: 1
apis:
- description: Capture website screenshots, PDFs, and page outputs via API.
  name: Allscreenshots API
  slug: allscreenshots-api
- baseURL: https://api.allscreenshots.com
  baseurl_source: declared
  description: The Screenshots API from allscreenshots-com — 2 operation(s) for screenshots.
  name: allscreenshots-com Screenshots API
  phrasing_intents:
  - id: createScreenshot
    intent: Capture a screenshot of a URL
    question: How do I take a screenshot of a website right away?
  - id: createAsyncScreenshot
    intent: Submit a screenshot job for later delivery
    question: Can I get a screenshot delivered to a webhook instead of waiting for it?
  phrasing_ops: 2
  slug: allscreenshots-com-screenshots-api
artifact_total: 14
asyncapis:
- description: ''
  name: Allscreenshots Com Webhooks
  slug: allscreenshots-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/allscreenshots-com/agentic-access/allscreenshots-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/allscreenshots-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/allscreenshots-com/plans/allscreenshots-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/allscreenshots-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/allscreenshots-com/rules/allscreenshots-com-rules.yml
  title: ''
  type: Spectral
  url: rules/allscreenshots-com-rules.yml
- group: design
  href: https://artifacts.apis.io/allscreenshots-com/json-ld/allscreenshots-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/allscreenshots-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/allscreenshots-com/vocabulary/allscreenshots-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/allscreenshots-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/allscreenshots-com/asyncapi/allscreenshots-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/allscreenshots-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/allscreenshots-com/data-model/allscreenshots-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/allscreenshots-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/allscreenshots-com/errors/allscreenshots-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/allscreenshots-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/allscreenshots-com/conformance/allscreenshots-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/allscreenshots-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/allscreenshots-com/llms/allscreenshots-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/allscreenshots-com-llms.txt
- group: other
  href: https://artifacts.apis.io/allscreenshots-com/a2a/allscreenshots-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/allscreenshots-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/allscreenshots-com/well-known/allscreenshots-com-crates-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/allscreenshots-com-crates-security.txt
- group: agent
  href: https://artifacts.apis.io/allscreenshots-com/well-known/allscreenshots-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/allscreenshots-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/allscreenshots-com/hosts/allscreenshots-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/allscreenshots-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/allscreenshots-com/vendors/allscreenshots-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/allscreenshots-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://allscreenshots.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://allscreenshots.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/allscreenshots
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.allscreenshots.com/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/allscreenshots-com/authentication/allscreenshots-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/allscreenshots-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/allscreenshots-com/security/allscreenshots-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/allscreenshots-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://allscreenshots.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.allscreenshots.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.allscreenshots.com/api-reference/screenshots
- group: commercial
  title: ''
  type: Pricing
  url: https://allscreenshots.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://allscreenshots.com/blog
- group: operate
  title: ''
  type: Changelog
  url: https://allscreenshots.com/changelog
- group: operate
  title: ''
  type: Support
  url: https://allscreenshots.com/support
- group: commercial
  href: https://artifacts.apis.io/allscreenshots-com/terms/allscreenshots-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/allscreenshots-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/allscreenshots-com/privacy/allscreenshots-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/allscreenshots-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/allscreenshots-com/eligibility/allscreenshots-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/allscreenshots-com-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/allscreenshots/allscreenshots-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://allscreenshots.com/.well-known/agent-skills/index.json
created: '2026-10-30'
description: Allscreenshots provides a screenshot API that enables developers, marketers, and founders to capture website screenshots programmatically. With a single API call, users can obtain pixel‑perfect images of any web page, customize output formats, handle full‑page captures, and integrate blocking of unwanted elements. The service offers a free tier with 100 screenshots, global regions, high uptime, and no infrastructure to manage, making it ideal for automating visual testing, content generation, and social media assets.
finops:
- has_sources: true
  method: derived
  name: allscreenshots-com Finops
  primary_unit: subscription
  service_category: ''
  slug: allscreenshots-com-finops
  template: false
image: https://og.allscreenshots.com/?url=https%3A%2F%2Fallscreenshots.com%2F
json_schemas:
- name: ScreenshotRequest
  property_count: 11
  slug: allscreenshots-com-screenshot-request
- name: ScreenshotResponse
  property_count: 4
  slug: allscreenshots-com-screenshot-response
jsonld:
- class_count: 2
  name: Allscreenshots Com Context
  property_count: 14
  slug: allscreenshots-com-context
layout: provider
modified: '2026-10-30'
name: allscreenshots-com
nav: Providers
network: true
overview: 'allscreenshots-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Screenshots API, and 1 more. Tagged areas include Company, Screenshots, Automation, Marketing, and Developers.


  The allscreenshots-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  allscreenshots-com''s developer surface includes getting-started guide, authentication, documentation, API reference, pricing, engineering blog, changelog, and 26 more developer resources.'
plans:
- name: allscreenshots-com Plans Pricing
  plan_count: 5
  slug: allscreenshots-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: allscreenshots-com API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: allscreenshots-com-rules
score:
  band: strong
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.57
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.8
    catalog_earned_first_party: 12.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 52.8
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/allscreenshots-com/allscreenshots-com-2026-11-03T120652.png
security:
- kind: authentication
  name: allscreenshots-com Authentication
  slug: allscreenshots-com-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: allscreenshots-com Domain Security
  slug: allscreenshots-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: create-async-screenshot
  slug: allscreenshots-com-create-async-screenshot
  url: https://artifacts.apis.io/allscreenshots-com/skills/allscreenshots-com-create-async-screenshot.md
- name: create-screenshot
  slug: allscreenshots-com-create-screenshot
  url: https://artifacts.apis.io/allscreenshots-com/skills/allscreenshots-com-create-screenshot.md
slug: allscreenshots-com
tags:
- Company
- Screenshots
- Automation
- Marketing
- Developers
website: https://allscreenshots.com/
---
