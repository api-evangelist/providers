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
    event_surface_described: verified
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
- description: Interactive TestChimp API reference for programmatic integration.
  name: TestChimp API
  slug: testchimp-api
artifact_total: 12
asyncapis:
- description: ''
  name: Testchimp Io Webhooks
  slug: testchimp-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/testchimp-io/plans/testchimp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/testchimp-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/testchimp-io/asyncapi/testchimp-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/testchimp-io-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/testchimp-io/changelog/testchimp-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/testchimp-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/testchimp-io/conformance/testchimp-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/testchimp-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/testchimp-io/llms/testchimp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/testchimp-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/testchimp-io/well-known/testchimp-io-har-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/testchimp-io-har-security.txt
- group: agent
  href: https://artifacts.apis.io/testchimp-io/well-known/testchimp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/testchimp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/testchimp-io/hosts/testchimp-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/testchimp-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/testchimp-io/vendors/testchimp-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/testchimp-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/testchimp-io/packages/testchimp-io-packages.yml
  title: ''
  type: SDKs
  url: packages/testchimp-io-packages.yml
- group: build
  href: https://artifacts.apis.io/testchimp-io/packages/testchimp-io-packages.yml
  title: ''
  type: Packages
  url: packages/testchimp-io-packages.yml
- group: docs
  title: ''
  type: APIReference
  url: https://testchimp.io/docs/programmatic-integration/api-reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://testchimp.io/docs/introduction/organization/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TestChimp
- group: auth
  href: https://artifacts.apis.io/testchimp-io/security/testchimp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/testchimp-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://testchimp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://testchimp.io/docs/introduction/quick-intro/
- group: company
  title: ''
  type: Blog
  url: https://testchimp.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://testchimp.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://testchimp.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://testchimp.io/terms-conditions
- group: auth
  title: ''
  type: TrustCenter
  url: https://testchimp.trust.site
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://api.trust.site/mcp
  - status: 403
    url: https://testchimp.trust.site/mcp
  - status: 200
    url: https://testchimp.io/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: TestChimp provides an AI‑driven QA platform that captures intent, generates test plans as code, and uses autonomous agents to measure coverage, posture, and security across web, mobile, and multi‑platform applications. It offers features like MeetBots, AgentWatch, and a trust center with SOC 2 Type II compliance, aiming to give teams release confidence through automated testing and governance.
image: https://testchimp.io/lp/v2/og-home_v01.png
json_schemas:
- name: PostApiV1ExportsAdvancedRequest
  property_count: 1
  slug: testchimp-io-post-api-v1-exports-advanced-request
- name: PostApiV1ExportsAdvancedResponse
  property_count: 1
  slug: testchimp-io-post-api-v1-exports-advanced-response
- name: PostRequest
  property_count: 2
  slug: testchimp-io-post-request
- name: PostWebhooksPartnerRequest
  property_count: 3
  slug: testchimp-io-post-webhooks-partner-request
- name: PostWebhooksPartnerResponse
  property_count: 1
  slug: testchimp-io-post-webhooks-partner-response
jsonld:
- class_count: 5
  name: Testchimp Io Context
  property_count: 8
  slug: testchimp-io-context
layout: provider
modified: '2026-11-26'
name: TestChimp
nav: Providers
network: true
overview: 'TestChimp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, QA, Testing, Automation, and Agents.


  The TestChimp catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  TestChimp''s developer surface includes changelog, API reference, getting-started guide, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: TestChimp Plans Pricing
  plan_count: 4
  slug: testchimp-io-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: TestChimp API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: testchimp-io-rules
score:
  band: developing
  composite: 44.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 43.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.56
  coverage:
    artifact_dirs: 25
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 34.1
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 44.6
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TestChimp Authentication
  slug: testchimp-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TestChimp Domain Security
  slug: testchimp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: testchimp-io
tags:
- Artificial Intelligence
- QA
- Testing
- Automation
- Agents
website: https://testchimp.io/
---
