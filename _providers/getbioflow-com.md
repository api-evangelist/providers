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
  band_gated_from: agent-native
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: BioFlow Agentic Access
  operation_count: 22
  slug: getbioflow-com-agentic-access
  summary_line: 22 operations · 13 acting
api_count: 1
apis:
- baseURL: https://app.getbioflow.com
  baseurl_source: declared
  description: The Analytics API from BioFlow — 1 operation(s) for analytics.
  name: BioFlow Analytics API
  slug: getbioflow-com-analytics-api
- baseURL: https://app.getbioflow.com
  baseurl_source: declared
  description: The Contacts API from BioFlow — 1 operation(s) for contacts.
  name: BioFlow Contacts API
  slug: getbioflow-com-contacts-api
- baseURL: https://app.getbioflow.com
  baseurl_source: declared
  description: The Files API from BioFlow — 1 operation(s) for files.
  name: BioFlow Files API
  slug: getbioflow-com-files-api
- baseURL: https://app.getbioflow.com
  baseurl_source: declared
  description: The Pages API from BioFlow — 5 operation(s) for pages.
  name: BioFlow Pages API
  slug: getbioflow-com-pages-api
- baseURL: https://app.getbioflow.com
  baseurl_source: declared
  description: The Usage API from BioFlow — 1 operation(s) for usage.
  name: BioFlow Usage API
  slug: getbioflow-com-usage-api
- baseURL: https://app.getbioflow.com
  baseurl_source: declared
  description: The Webhook Endpoints API from BioFlow — 7 operation(s) for webhook endpoints.
  name: BioFlow Webhook Endpoints API
  slug: getbioflow-com-webhook-endpoints-api
artifact_total: 23
asyncapis:
- description: ''
  name: Getbioflow Com Webhooks
  slug: getbioflow-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/getbioflow-com/capabilities/getbioflow-com-capability-edges.yml
  title: BioFlow Business Capability Map
  type: CapabilityMap
  url: capabilities/getbioflow-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/getbioflow-com/agentic-access/getbioflow-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/getbioflow-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/getbioflow-com/plans/getbioflow-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getbioflow-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getbioflow-com/rules/getbioflow-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getbioflow-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getbioflow-com/json-ld/getbioflow-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getbioflow-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getbioflow-com/vocabulary/getbioflow-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getbioflow-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/getbioflow-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/getbioflow-com/asyncapi/getbioflow-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getbioflow-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/getbioflow-com/data-model/getbioflow-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getbioflow-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getbioflow-com/changelog/getbioflow-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getbioflow-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://app.getbioflow.com/terms
- group: auth
  href: https://artifacts.apis.io/getbioflow-com/authentication/getbioflow-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getbioflow-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/getbioflow-com/errors/getbioflow-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/getbioflow-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/getbioflow-com/conformance/getbioflow-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getbioflow-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getbioflow-com/llms/getbioflow-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getbioflow-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/getbioflow-com/well-known/getbioflow-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/getbioflow-com-security.txt
- group: agent
  href: https://artifacts.apis.io/getbioflow-com/well-known/getbioflow-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getbioflow-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getbioflow-com/hosts/getbioflow-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getbioflow-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getbioflow-com/vendors/getbioflow-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getbioflow-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/getbioflow-com/packages/getbioflow-com-packages.yml
  title: ''
  type: SDKs
  url: packages/getbioflow-com-packages.yml
- group: build
  href: https://artifacts.apis.io/getbioflow-com/packages/getbioflow-com-packages.yml
  title: ''
  type: Packages
  url: packages/getbioflow-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.getbioflow.com/terms
- group: operate
  title: ''
  type: Support
  url: https://support.getbioflow.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getbioflow.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.getbioflow.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getbioflow.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.getbioflow.com/signin
- group: start
  title: ''
  type: DeveloperPortal
  url: https://getbioflow.com/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://getbioflow.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://getbioflow.com/agent-setup
- group: docs
  title: ''
  type: Documentation
  url: https://dev.getbioflow.com/
- group: docs
  title: ''
  type: APIReference
  url: https://getbioflow.com/docs/api-reference
- group: auth
  href: https://artifacts.apis.io/getbioflow-com/security/getbioflow-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getbioflow-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getbioflow-com/security/getbioflow-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbioflow-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getbioflow.com/
created: '2026-11-09'
description: BioFlow provides an AI‑powered link‑in‑bio page builder that lets users create customizable landing pages, connect tools, and generate content via an intelligent agent. The platform offers a free tier with no credit‑card required and targets creators, influencers, and businesses seeking a simple way to showcase their online presence. Features include drag‑and‑drop design, AI‑generated copy, and integrations with popular services.
image: https://getbioflow.com/logo-mark-dark.svg
json_schemas:
- name: AnalyticsSummary
  property_count: 5
  slug: getbioflow-com-analytics-summary
- name: ContactList
  property_count: 3
  slug: getbioflow-com-contact-list
- name: FileList
  property_count: 3
  slug: getbioflow-com-file-list
- name: Page
  property_count: 10
  slug: getbioflow-com-page
- name: UpdatePageRequest
  property_count: 6
  slug: getbioflow-com-update-page-request
- name: Usage
  property_count: 5
  slug: getbioflow-com-usage
- name: WebhookDelivery
  property_count: 9
  slug: getbioflow-com-webhook-delivery
- name: WebhookEndpoint
  property_count: 11
  slug: getbioflow-com-webhook-endpoint
jsonld:
- class_count: 28
  name: Getbioflow Com Context
  property_count: 76
  slug: getbioflow-com-context
layout: provider
modified: '2026-11-09'
name: BioFlow
nav: Providers
network: true
overview: 'BioFlow publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Contacts API, Files API, and 3 more. Tagged areas include Artificial Intelligence, Link-in-bio, Page Builder, No-Code, and Free Tier.


  The BioFlow catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  BioFlow''s developer surface includes changelog, authentication, support, pricing, getting-started guide, documentation, API reference, and 28 more developer resources.'
plans:
- name: BioFlow Plans Pricing
  plan_count: 3
  slug: getbioflow-com-plans-pricing
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: BioFlow API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 4
  slug: getbioflow-com-rules
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.69
  coverage:
    artifact_dirs: 26
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 86.6
    developer_ergonomics: 62.2
    discoverability: 83.9
    operational_transparency: 45.2
  previous_composite: 64.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/getbioflow-com/getbioflow-com-2026-12-08T212000.png
security:
- kind: authentication
  name: BioFlow Authentication
  slug: getbioflow-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: BioFlow Domain Security
  slug: getbioflow-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BioFlow Vulnerability Disclosure
  slug: getbioflow-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: getbioflow-com-create-and-publish-page
  slug: getbioflow-com-create-and-publish-page
  url: https://artifacts.apis.io/getbioflow-com/skills/getbioflow-com-create-and-publish-page.md
slug: getbioflow-com
tags:
- Artificial Intelligence
- Link-in-bio
- Page Builder
- No-Code
- Free Tier
website: https://getbioflow.com/
---
