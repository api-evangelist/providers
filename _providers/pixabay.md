---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
    event_surface_described: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.3
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Search and retrieve royalty-free images, illustrations, and vectors. Filter by category, image type, orientation, color, and more. Returns image URLs at multiple resolutions.
  name: Pixabay Image API
  slug: images
- description: Search and retrieve royalty-free videos with multiple resolutions (large, medium, small, tiny) and dimensions metadata.
  name: Pixabay Video API
  slug: videos
- baseURL: https://api.bugcrowd.com
  baseurl_source: declared
  description: Pixabay API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-11); not the provider's own document.
  name: Pixabay API
  slug: pixabay-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/pixabay/rules/pixabay-rules.yml
  title: ''
  type: Spectral
  url: rules/pixabay-rules.yml
- group: design
  href: https://artifacts.apis.io/pixabay/json-ld/pixabay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pixabay-context.jsonld
- group: design
  href: https://artifacts.apis.io/pixabay/vocabulary/pixabay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pixabay-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/pixabay/data-model/pixabay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pixabay-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pixabay/changelog/pixabay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pixabay-changelog.yml
- group: design
  href: https://artifacts.apis.io/pixabay/conformance/pixabay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pixabay-conformance.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bugcrowd.com/customers/quick-start/customer-documentation-overview
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bugcrowd.com/
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/pixabay
- group: other
  href: https://artifacts.apis.io/pixabay/hosts/pixabay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pixabay-hosts.yml
- group: build
  href: https://artifacts.apis.io/pixabay/integrations/pixabay-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/pixabay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/pixabay/vendors/pixabay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pixabay-vendors.yml
- group: build
  href: https://artifacts.apis.io/pixabay/packages/pixabay-packages.yml
  title: ''
  type: SDKs
  url: packages/pixabay-packages.yml
- group: build
  href: https://artifacts.apis.io/pixabay/packages/pixabay-packages.yml
  title: ''
  type: Packages
  url: packages/pixabay-packages.yml
- group: company
  title: ''
  type: Blog
  url: https://pixabay.com/blog/
- group: auth
  href: https://artifacts.apis.io/pixabay/security/pixabay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pixabay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pixabay/security/pixabay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pixabay-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pixabay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pixabay
- group: company
  title: ''
  type: Website
  url: https://pixabay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://pixabay.com/api/docs/
- group: operate
  title: ''
  type: Support
  url: https://pixabay.com/service/faq/
- group: commercial
  href: https://artifacts.apis.io/pixabay/plans/pixabay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pixabay-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pixabay/rate-limits/pixabay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pixabay-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pixabay/finops/pixabay-finops.yml
  title: ''
  type: FinOps
  url: finops/pixabay-finops.yml
coverage:
  checked: '2026-12-10'
  detail: Pixabay API requires an API key for all requests, preventing public access to the contract.
  evidence:
  - status: 200
    url: https://pixabay.com/api/docs/
  reason: auth-required
  state: gated
created: '2026-05-08'
description: Pixabay provides a vast collection of free stock media, including photos, illustrations, vectors, videos, music, and sound effects, contributed by a global community of creators. Its public REST API enables developers to search and retrieve these assets programmatically, supporting queries by keywords, categories, colors, orientation, and more. Access requires a free API key obtained through a simple registration process, and the service is offered under a permissive content license for both personal and commercial use.
finops:
- has_sources: true
  method: generated
  name: Pixabay Finops
  primary_unit: ''
  service_category: Stock Media
  slug: pixabay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pixabay.png
json_schemas:
- name: GetApiResponse
  property_count: 3
  slug: pixabay-get-api-response
- name: GetApiVideosResponse
  property_count: 3
  slug: pixabay-get-api-videos-response
- name: GetSubmissionsIdActivitiesResponse
  property_count: 4
  slug: pixabay-get-submissions-id-activities-response
- name: GetTeamsIdMembersResponse
  property_count: 4
  slug: pixabay-get-teams-id-members-response
- name: GetTeamsIdResponse
  property_count: 3
  slug: pixabay-get-teams-id-response
- name: PostAccessInvitationsResponse
  property_count: 2
  slug: pixabay-post-access-invitations-response
jsonld:
- class_count: 39
  name: Pixabay Context
  property_count: 7
  slug: pixabay-context
layout: provider
modified: '2026-10-06'
name: Pixabay
nav: Providers
network: true
overview: 'Pixabay is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Stock Media, Image, Video, Illustrations, and Free.


  The Pixabay catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Pixabay''s developer surface includes changelog, getting-started guide, documentation, engineering blog, support, and 20 more developer resources.'
plans:
- name: Pixabay Plans Pricing
  plan_count: 1
  slug: pixabay-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 2
  name: Pixabay Rate Limits
  slug: pixabay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Pixabay API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 2
  slug: pixabay-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 30.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.12
  coverage:
    artifact_dirs: 26
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 4.3
    contract_governance: 22.0
    contract_quality: 27.2
    developer_ergonomics: 44.2
    discoverability: 71.4
    operational_transparency: 33.3
  previous_composite: 31.2
  provenance:
    conformance: derived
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
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pixabay/pixabay-2026-06-20T191736.png
security:
- kind: domain-security
  name: Pixabay Domain Security
  slug: pixabay-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Pixabay Vulnerability Disclosure
  slug: pixabay-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
slug: pixabay
tags:
- Stock Media
- Image
- Video
- Illustrations
- Free
- Search
website: https://pixabay.com/
---
