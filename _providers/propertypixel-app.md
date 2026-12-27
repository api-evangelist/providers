---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: PropertyPixel Agentic Access
  operation_count: 29
  slug: propertypixel-app-agentic-access
  summary_line: 29 operations · 16 acting
api_count: 1
apis:
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: The workspace this credential is connected to, its plan and credit balance.
  name: PropertyPixel Account API
  slug: propertypixel-app-account-api
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: Signed download links and zip archives.
  name: PropertyPixel Downloads API
  slug: propertypixel-app-downloads-api
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: The enhancement types and design styles you can request.
  name: PropertyPixel Edit options API
  slug: propertypixel-app-edit-options-api
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: Photo enhancement and virtual staging. Spends credits.
  name: PropertyPixel Editing API
  slug: propertypixel-app-editing-api
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: Status, results and picks of enhancement and staging jobs.
  name: PropertyPixel Jobs API
  slug: propertypixel-app-jobs-api
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: 'Listing videos made from a project''s photos: create a free draft, edit it, generate AI video clips (spends credits) and render MP4 files to download.'
  name: PropertyPixel Listing videos API
  slug: propertypixel-app-listing-videos-api
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: Source photos in a project.
  name: PropertyPixel Photos API
  slug: propertypixel-app-photos-api
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: Properties. Each project holds the photos and results for one listing.
  name: PropertyPixel Projects API
  slug: propertypixel-app-projects-api
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: Price a spending request before running it.
  name: PropertyPixel Quotes API
  slug: propertypixel-app-quotes-api
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: Suggested edits for each photo (free), and applying them (spends credits).
  name: PropertyPixel Recommendations API
  slug: propertypixel-app-recommendations-api
- baseURL: https://api.propertypixel.app/v1
  baseurl_source: declared
  description: Signed uploads from a script, and no-login upload links for a phone.
  name: PropertyPixel Uploads API
  slug: propertypixel-app-uploads-api
artifact_total: 29
asyncapis:
- description: ''
  name: Propertypixel App Webhooks
  slug: propertypixel-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/propertypixel-app/capabilities/propertypixel-app-capability-edges.yml
  title: PropertyPixel Business Capability Map
  type: CapabilityMap
  url: capabilities/propertypixel-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/propertypixel-app/agentic-access/propertypixel-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/propertypixel-app-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/propertypixel-app/rate-limits/propertypixel-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/propertypixel-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/propertypixel-app/plans/propertypixel-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propertypixel-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/propertypixel-app/rules/propertypixel-app-rules.yml
  title: ''
  type: Spectral
  url: rules/propertypixel-app-rules.yml
- group: design
  href: https://artifacts.apis.io/propertypixel-app/json-ld/propertypixel-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/propertypixel-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/propertypixel-app/vocabulary/propertypixel-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/propertypixel-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/propertypixel-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/propertypixel-app/asyncapi/propertypixel-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/propertypixel-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/propertypixel-app/data-model/propertypixel-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/propertypixel-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/propertypixel-app/changelog/propertypixel-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/propertypixel-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/propertypixel-app/conventions/propertypixel-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/propertypixel-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/propertypixel-app/conventions/propertypixel-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/propertypixel-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/propertypixel-app/authentication/propertypixel-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propertypixel-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/propertypixel-app/errors/propertypixel-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/propertypixel-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/propertypixel-app/conformance/propertypixel-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propertypixel-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propertypixel-app/llms/propertypixel-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propertypixel-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/propertypixel-app/well-known/propertypixel-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propertypixel-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/propertypixel-app/hosts/propertypixel-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/propertypixel-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/propertypixel-app/vendors/propertypixel-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/propertypixel-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://propertypixel.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.propertypixel.app/docs/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.propertypixel.app/docs/quickstart/chatgpt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.propertypixel.app
- group: docs
  title: ''
  type: APIReference
  url: https://docs.propertypixel.app/docs/api
- group: auth
  href: https://artifacts.apis.io/propertypixel-app/security/propertypixel-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propertypixel-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propertypixel.app/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propertypixel.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propertypixel.app/terms
- group: company
  title: ''
  type: Blog
  url: https://propertypixel.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://propertypixel.app/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://propertypixel.app/mcp
created: '2026-11-22'
description: PropertyPixel provides AI-powered real estate photo editing and virtual staging services. Their platform lets users quickly enhance property images, remove clutter, adjust lighting, and generate virtual staging, video tours, and 3D walkthroughs. The service offers a free trial with five edits and aims to streamline real estate marketing by delivering high‑quality visuals in under a minute per photo.
image: https://propertypixel.app/images/og/propertypixel-reimagined-v1.png
json_schemas:
- name: Account
  property_count: 8
  slug: propertypixel-app-account
- name: Job
  property_count: 21
  slug: propertypixel-app-job
- name: ListingVideoChange
  property_count: 20
  slug: propertypixel-app-listing-video-change
- name: ListingVideoEditOp
  property_count: 0
  slug: propertypixel-app-listing-video-edit-op
- name: ListingVideo
  property_count: 19
  slug: propertypixel-app-listing-video
- name: ProjectDetail
  property_count: 13
  slug: propertypixel-app-project-detail
jsonld:
- class_count: 36
  name: Propertypixel App Context
  property_count: 101
  slug: propertypixel-app-context
layout: provider
modified: '2026-11-22'
name: PropertyPixel
nav: Providers
network: true
overview: 'PropertyPixel publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Downloads API, Edit options API, and 8 more. Tagged areas include Real Estate, Artificial Intelligence, Photo Editing, Virtual Staging, and Marketing.


  The PropertyPixel catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PropertyPixel''s developer surface includes changelog, authentication, getting-started guide, API reference, engineering blog, pricing, documentation, and 25 more developer resources.'
plans:
- name: PropertyPixel Plans Pricing
  plan_count: 3
  slug: propertypixel-app-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 2
  name: PropertyPixel Rate Limits
  slug: propertypixel-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: PropertyPixel API Rules
  rule_count: 75
  severity_counts:
    error: 67
    hint: 0
    info: 3
    warn: 5
  slug: propertypixel-app-rules
scopes:
- name: PropertyPixel Scopes
  scope_count: 0
  slug: propertypixel-app-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 57.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.59
  coverage:
    artifact_dirs: 30
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 72.8
    developer_ergonomics: 52.9
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: PropertyPixel Authentication
  slug: propertypixel-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PropertyPixel Domain Security
  slug: propertypixel-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: propertypixel-app-create-and-export-listing-video
  slug: propertypixel-app-create-and-export-listing-video
  url: https://artifacts.apis.io/propertypixel-app/skills/propertypixel-app-create-and-export-listing-video.md
- name: propertypixel-app-download-zip
  slug: propertypixel-app-download-zip
  url: https://artifacts.apis.io/propertypixel-app/skills/propertypixel-app-download-zip.md
- name: propertypixel-app-upload-file
  slug: propertypixel-app-upload-file
  url: https://artifacts.apis.io/propertypixel-app/skills/propertypixel-app-upload-file.md
slug: propertypixel-app
tags:
- Real Estate
- Artificial Intelligence
- Photo Editing
- Virtual Staging
- Marketing
website: https://propertypixel.app/
---
