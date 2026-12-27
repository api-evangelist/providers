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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Treza Agentic Access
  operation_count: 61
  slug: trezalabs-com-agentic-access
  summary_line: 61 operations · 38 acting
api_count: 1
apis:
- baseURL: https://www.trezalabs.com
  baseurl_source: declared
  description: The Account API from Treza — 1 operation(s) for account.
  name: Treza Account API
  slug: trezalabs-com-account-api
- baseURL: https://www.trezalabs.com
  baseurl_source: declared
  description: The Billing API from Treza — 1 operation(s) for billing.
  name: Treza Billing API
  slug: trezalabs-com-billing-api
- baseURL: https://www.trezalabs.com
  baseurl_source: declared
  description: The Pipelines API from Treza — 2 operation(s) for pipelines.
  name: Treza Pipelines API
  slug: trezalabs-com-pipelines-api
- baseURL: https://www.trezalabs.com
  baseurl_source: declared
  description: The Tools API from Treza — 37 operation(s) for tools.
  name: Treza Tools API
  slug: trezalabs-com-tools-api
- baseURL: https://www.trezalabs.com
  baseurl_source: declared
  description: The X402 API from Treza — 13 operation(s) for x402.
  name: Treza X402 API
  slug: trezalabs-com-x402-api
artifact_total: 15
asyncapis:
- description: ''
  name: Trezalabs Com Webhooks
  slug: trezalabs-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/trezalabs-com/capabilities/trezalabs-com-capability-edges.yml
  title: Treza Business Capability Map
  type: CapabilityMap
  url: capabilities/trezalabs-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trezalabs-com/agentic-access/trezalabs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trezalabs-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trezalabs-com/plans/trezalabs-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trezalabs-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trezalabs-com/rules/trezalabs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/trezalabs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/trezalabs-com/json-ld/trezalabs-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trezalabs-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/trezalabs-com/vocabulary/trezalabs-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trezalabs-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trezalabs-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trezalabs-com/asyncapi/trezalabs-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/trezalabs-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/trezalabs-com/data-model/trezalabs-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trezalabs-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/trezalabs-com/authentication/trezalabs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trezalabs-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/trezalabs-com/errors/trezalabs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trezalabs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trezalabs-com/conformance/trezalabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trezalabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trezalabs-com/llms/trezalabs-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trezalabs-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/trezalabs-com/well-known/trezalabs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trezalabs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/trezalabs-com/hosts/trezalabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trezalabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/trezalabs-com/vendors/trezalabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/trezalabs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://docs.trezalabs.com/terms-and-privacy/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://docs.trezalabs.com/terms-and-privacy/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.trezalabs.com/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/treza-labs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.trezalabs.com/blog/how-to-run-openclaw-in-docker-complete-setup-guide
- group: auth
  href: https://artifacts.apis.io/trezalabs-com/security/trezalabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trezalabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trezalabs.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.trezalabs.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.trezalabs.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trezalabs.com/api/pipeline-api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.trezalabs.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.trezalabs.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.trezalabs.com/support
created: '2026-11-26'
description: Treza provides an AI-powered video pipeline platform that enables developers to build, edit, and publish generative media workflows. Users can chain models, transforms, and guardrails into customizable pipelines, then expose a single API for video, image, and audio generation. The service includes built‑in security, model versioning, and integration tools for seamless deployment across cloud environments.
image: https://www.trezalabs.com/og/home
json_schemas:
- name: RunAccepted
  property_count: 4
  slug: trezalabs-com-run-accepted
- name: RunStatus
  property_count: 8
  slug: trezalabs-com-run-status
jsonld:
- class_count: 4
  name: Trezalabs Com Context
  property_count: 18
  slug: trezalabs-com-context
layout: provider
modified: '2026-11-26'
name: Treza
nav: Providers
network: true
overview: 'Treza publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Account API, Billing API, Pipelines API, and 2 more. Tagged areas include Artificial Intelligence, Video, Generative Media, Platform, and Automation.


  The Treza catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Treza''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, support, and 22 more developer resources.'
plans:
- name: Treza Plans Pricing
  plan_count: 4
  slug: trezalabs-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: Treza API Rules
  rule_count: 58
  severity_counts:
    error: 50
    hint: 0
    info: 2
    warn: 6
  slug: trezalabs-com-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.24
      facet: regulatory
      mean: 17.9
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.62
  coverage:
    artifact_dirs: 26
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 60.1
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Treza Authentication
  slug: trezalabs-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Treza Domain Security
  slug: trezalabs-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: trezalabs-com-generate-and-poll-video
  slug: trezalabs-com-generate-and-poll-video
  url: https://artifacts.apis.io/trezalabs-com/skills/trezalabs-com-generate-and-poll-video.md
slug: trezalabs-com
tags:
- Artificial Intelligence
- Video
- Generative Media
- Platform
- Automation
website: https://trezalabs.com/
---
