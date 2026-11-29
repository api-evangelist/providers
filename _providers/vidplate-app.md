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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: VidPlate Agentic Access
  operation_count: 36
  slug: vidplate-app-agentic-access
  summary_line: 36 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.vidplate.app/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Health and the key in use.
  name: VidPlate Account API
  slug: vidplate-app-account-api
- baseURL: https://api.vidplate.app/v1
  baseurl_source: declared
  description: 'Your workspace''s Browser Nodes: online, processing or offline, and what they can render.'
  name: VidPlate Render nodes API
  slug: vidplate-app-render-nodes-api
- baseURL: https://api.vidplate.app/v1
  baseurl_source: declared
  description: '3D render presets: named Volt or Prism settings, made in the developer console, that a render names by code.'
  name: VidPlate Render presets API
  slug: vidplate-app-render-presets-api
- baseURL: https://api.vidplate.app/v1
  baseurl_source: declared
  description: Create renders, follow their status and download the outputs.
  name: VidPlate Renders API
  slug: vidplate-app-renders-api
- baseURL: https://api.vidplate.app/v1
  baseurl_source: declared
  description: 'Bring your own storage (Growth and above): your own S3-compatible buckets that outputs are delivered to.'
  name: VidPlate Storage destinations API
  slug: vidplate-app-storage-destinations-api
- baseURL: https://api.vidplate.app/v1
  baseurl_source: declared
  description: Your templates, their versions and each version's input schema.
  name: VidPlate Templates API
  slug: vidplate-app-templates-api
- baseURL: https://api.vidplate.app/v1
  baseurl_source: declared
  description: Images and 3D models to use as field values.
  name: VidPlate Uploads API
  slug: vidplate-app-uploads-api
- baseURL: https://api.vidplate.app/v1
  baseurl_source: declared
  description: Where VidPlate sends render and template events.
  name: VidPlate Webhook endpoints API
  slug: vidplate-app-webhook-endpoints-api
artifact_total: 29
asyncapis:
- description: ''
  name: Vidplate App Webhooks
  slug: vidplate-app-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/vidplate-app/rate-limits/vidplate-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vidplate-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vidplate-app/plans/vidplate-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vidplate-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vidplate-app/changelog/vidplate-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vidplate-app-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://vidplate.app/developers/docs/changelog#versioning-policy
- group: design
  href: https://artifacts.apis.io/vidplate-app/lifecycle/vidplate-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vidplate-app-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/vidplate-app/well-known/vidplate-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vidplate-app-security.txt
- group: auth
  href: https://artifacts.apis.io/vidplate-app/well-known/vidplate-app-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vidplate-app-api-security.txt
- group: agent
  href: https://artifacts.apis.io/vidplate-app/well-known/vidplate-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vidplate-app-well-known.yml
- group: agent
  href: https://artifacts.apis.io/vidplate-app/agentic-access/vidplate-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vidplate-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vidplate-app/rules/vidplate-app-rules.yml
  title: ''
  type: Spectral
  url: rules/vidplate-app-rules.yml
- group: design
  href: https://artifacts.apis.io/vidplate-app/json-ld/vidplate-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vidplate-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/vidplate-app/vocabulary/vidplate-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vidplate-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vidplate-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vidplate-app/asyncapi/vidplate-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vidplate-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vidplate-app/data-model/vidplate-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vidplate-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/vidplate-app/conventions/vidplate-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vidplate-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/vidplate-app/conventions/vidplate-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vidplate-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/vidplate-app/errors/vidplate-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vidplate-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vidplate-app/conformance/vidplate-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidplate-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vidplate-app/llms/vidplate-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidplate-app-llms.txt
- group: other
  href: https://artifacts.apis.io/vidplate-app/hosts/vidplate-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidplate-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/vidplate-app/vendors/vidplate-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vidplate-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidplate.app/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://vidplate.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidplate.app/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://vidplate.app/developers/docs/changelog
- group: auth
  href: https://artifacts.apis.io/vidplate-app/authentication/vidplate-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vidplate-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vidplate-app/security/vidplate-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vidplate-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vidplate-app/security/vidplate-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidplate-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidplate.app
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vidplate.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://vidplate.app/developers/docs
- group: docs
  title: ''
  type: APIReference
  url: https://vidplate.app/developers/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://vidplate.app/developers/docs/quick-start
- group: commercial
  title: ''
  type: Pricing
  url: https://vidplate.app/developers/pricing
- group: start
  title: ''
  type: SignUp
  url: https://vidplate.app/login
created: '2026-10-30'
description: VidPlate is a cloud‑based video rendering platform that lets agencies, studios, and in‑house teams automate the creation of video, social, digital, and print media. Through a set of RESTful APIs, developers can define templates, supply JSON data, and trigger high‑quality 4K video renders using either real‑time 3D engines (VidPlate Volt) or film‑style rendering (VidPlate Prism). The service supports multiple codecs, custom storage destinations, and webhook callbacks for render completion, while offering a sandbox environment for testing and iteration.
finops:
- has_sources: true
  method: derived
  name: VidPlate Finops
  primary_unit: subscription
  service_category: ''
  slug: vidplate-app-finops
  template: false
image: https://vidplate.app/VIDPLATE-V-LOGO-PURPLE.svg
json_schemas:
- name: RenderEstimate
  property_count: 12
  slug: vidplate-app-render-estimate
- name: RenderNode
  property_count: 8
  slug: vidplate-app-render-node
- name: RenderPresetList
  property_count: 4
  slug: vidplate-app-render-preset-list
- name: Render
  property_count: 22
  slug: vidplate-app-render
- name: StorageDestination
  property_count: 18
  slug: vidplate-app-storage-destination
- name: TemplateFields
  property_count: 9
  slug: vidplate-app-template-fields
- name: TemplateVersion
  property_count: 16
  slug: vidplate-app-template-version
- name: Upload
  property_count: 14
  slug: vidplate-app-upload
- name: WebhookEndpointList
  property_count: 4
  slug: vidplate-app-webhook-endpoint-list
- name: WebhookEndpoint
  property_count: 11
  slug: vidplate-app-webhook-endpoint
jsonld:
- class_count: 25
  name: Vidplate App Context
  property_count: 128
  slug: vidplate-app-context
layout: provider
modified: '2026-10-30'
name: VidPlate
nav: Providers
network: true
overview: 'VidPlate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Render nodes API, Render presets API, and 5 more. Tagged areas include Company, Video, Rendering, 3D, and Templates.


  The VidPlate catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  VidPlate''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, pricing, signup flow, and 29 more developer resources.'
plans:
- name: VidPlate Plans Pricing
  plan_count: 9
  slug: vidplate-app-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 6
  name: VidPlate Rate Limits
  slug: vidplate-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: VidPlate API Rules
  rule_count: 64
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 9
  slug: vidplate-app-rules
score:
  band: exemplar
  composite: 68.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 64.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.52
  coverage:
    artifact_dirs: 40
    catalog_earned: 89.8
    catalog_earned_first_party: 24.0
    catalog_gap: 25.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.3
  facets:
    access_clarity: 68.1
    contract_governance: 22.0
    contract_quality: 75.3
    developer_ergonomics: 56.4
    discoverability: 91.1
    operational_transparency: 66.7
  previous_composite: 67.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/vidplate-app/vidplate-app-2026-11-03T145818.png
security:
- kind: authentication
  name: VidPlate Authentication
  slug: vidplate-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: VidPlate Domain Security
  slug: vidplate-app-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: VidPlate Vulnerability Disclosure
  slug: vidplate-app-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: create-render
  slug: vidplate-app-create-render
slug: vidplate-app
tags:
- Company
- Video
- Rendering
- 3D
- Templates
website: https://vidplate.app
---
