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
    auth_clarity: served
    cli: quarter
    consent_identity: signal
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://inference.ai.neevcloud.com
  baseurl_source: declared
  description: 'NeevCloud API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: NeevCloud API
  slug: neevcloud-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/neevcloud-com/capabilities/neevcloud-com-capability-edges.yml
  title: NeevCloud Business Capability Map
  type: CapabilityMap
  url: capabilities/neevcloud-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/neevcloud-com/plans/neevcloud-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neevcloud-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/neevcloud-com/rules/neevcloud-com-rules.yml
  title: ''
  type: Spectral
  url: rules/neevcloud-com-rules.yml
- group: design
  href: https://artifacts.apis.io/neevcloud-com/json-ld/neevcloud-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/neevcloud-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/neevcloud-com/vocabulary/neevcloud-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/neevcloud-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/neevcloud-com/data-model/neevcloud-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/neevcloud-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/neevcloud-com/cli/neevcloud-com-cli.yml
  title: ''
  type: CLI
  url: cli/neevcloud-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/neevcloud-com/changelog/neevcloud-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/neevcloud-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/neevcloud-com/authentication/neevcloud-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/neevcloud-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/neevcloud-com/conformance/neevcloud-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/neevcloud-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/neevcloud-com/llms/neevcloud-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neevcloud-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/neevcloud-com/well-known/neevcloud-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neevcloud-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/neevcloud-com/hosts/neevcloud-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neevcloud-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/neevcloud-com/vendors/neevcloud-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neevcloud-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://neevcloud.com/trust-center
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neevcloud.com/terms-and-conditions
- group: start
  title: ''
  type: SignUp
  url: https://signup.neevcloud.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neevcloud.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://neevcloud.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://neevcloud.com/leadership
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/neevcloud
- group: start
  title: ''
  type: DeveloperPortal
  url: https://neevcloud.com/developers
- group: auth
  href: https://artifacts.apis.io/neevcloud-com/security/neevcloud-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neevcloud-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neevcloud.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ai.neevcloud.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ai.neevcloud.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ai.neevcloud.com/getting-started
- group: operate
  title: ''
  type: Support
  url: https://neevcloud.com/contact-neevcloud
- group: company
  title: ''
  type: Blog
  url: https://neevcloud.com/blog
created: '2026-11-19'
description: NeevCloud provides an AI Supercloud platform offering GPU clusters, serverless inference, managed Kubernetes, and AI model APIs. It targets enterprises in BFSI, healthcare, public sector, defence, and media, emphasizing data sovereignty with India-resident compute and compliance certifications such as SOC 2 Type II, ISO 27001, ISO 27017, ISO 20000-1, and ISO 9001. The platform includes sandbox environments, model marketplaces, and tools for building and deploying AI agents and applications.
image: https://neevcloud.com/images/og/neevcloud-og.jpg
json_schemas:
- name: GetApiReferenceAiAgentMdResponse
  property_count: 3
  slug: neevcloud-com-get-api-reference-ai-agent-md-response
- name: GetApiV1Beta1InventoryGpuNotifyAvailabilityResponse
  property_count: 3
  slug: neevcloud-com-get-api-v1-beta1-inventory-gpu-notify-availability-response
- name: GetApiV1Beta1InventoryGpuconfigResponse
  property_count: 4
  slug: neevcloud-com-get-api-v1-beta1-inventory-gpuconfig-response
- name: GetApiV1Beta1InventoryVmconfigResponse
  property_count: 4
  slug: neevcloud-com-get-api-v1-beta1-inventory-vmconfig-response
- name: PostApiV1Beta1InventoryGpuNotifyAvailabilityResponse
  property_count: 4
  slug: neevcloud-com-post-api-v1-beta1-inventory-gpu-notify-availability-response
- name: PostV1ChatCompletionsResponse
  property_count: 1
  slug: neevcloud-com-post-v1-chat-completions-response
jsonld:
- class_count: 8
  name: Neevcloud Com Context
  property_count: 9
  slug: neevcloud-com-context
layout: provider
modified: '2026-11-19'
name: NeevCloud
nav: Providers
network: true
overview: 'NeevCloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Cloud, Supercloud, GPU, and Kubernetes.


  The NeevCloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NeevCloud''s developer surface includes CLI, changelog, authentication, signup flow, documentation, API reference, getting-started guide, and 22 more developer resources.'
plans:
- name: NeevCloud Plans Pricing
  plan_count: 4
  slug: neevcloud-com-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: NeevCloud API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 6
  slug: neevcloud-com-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    base: 44.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.56
  coverage:
    artifact_dirs: 23
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 65.1
    discoverability: 76.8
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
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
  name: NeevCloud Authentication
  slug: neevcloud-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: NeevCloud Domain Security
  slug: neevcloud-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: neevcloud-com
tags:
- Artificial Intelligence
- Cloud
- Supercloud
- GPU
- Kubernetes
website: https://neevcloud.com/
---
