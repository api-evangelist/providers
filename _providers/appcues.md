---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agent_skills: verified
    agentic_access: derived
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 0
  name: Appcues Agentic Access
  operation_count: 44
  slug: appcues-agentic-access
  summary_line: 44 operations · 25 acting
api_count: 1
apis:
- description: Appcues Public API exposes flows, mobile experiences, pins, launchpads, banners, checklists, embeds, NPS, segments, users, groups, events, jobs, and SDK key management. US and EU regions are supported
  name: Appcues Public API
  slug: appcues-public-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Banners API from Appcues — 4 operation(s) for banners.
  name: Appcues Banners API
  phrasing_intents:
  - id: getV2AccountsByAccountIdBanners
    intent: List banners in an account
    question: What banners are configured in my Appcues account?
  - id: getV2AccountsByAccountIdBannersByBannerId
    intent: Get a banner
    question: How do I fetch one banner by its ID?
  - id: postV2AccountsByAccountIdBannersByBannerIdPublish
    intent: Publish a banner
    question: How do I make a banner live for users?
  - id: postV2AccountsByAccountIdBannersByBannerIdUnpublish
    intent: Unpublish a banner
    question: How do I take a banner off the site without deleting it?
  phrasing_ops: 4
  slug: appcues-banners-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Events API from Appcues — 1 operation(s) for events.
  name: Appcues Events API
  phrasing_intents:
  - id: getV2AccountsByAccountIdUsersByUserIdEvents
    intent: List a user's tracked events
    question: What events has a particular user triggered in my account?
  - id: postV2AccountsByAccountIdUsersByUserIdEvents
    intent: Track an event for a user
    question: How do I record a custom event for a user?
  phrasing_ops: 2
  slug: appcues-events-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Exports API from Appcues — 1 operation(s) for exports.
  name: Appcues Exports API
  phrasing_intents:
  - id: postV2AccountsByAccountIdExportEvents
    intent: Export an account's events
    question: How do I pull all the events from an account into a file?
  phrasing_ops: 1
  slug: appcues-exports-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Flows API from Appcues — 4 operation(s) for flows.
  name: Appcues Flows API
  phrasing_intents:
  - id: getV2AccountsByAccountIdFlows
    intent: List flows in an account
    question: Which onboarding flows are set up in my account?
  - id: getV2AccountsByAccountIdFlowsByFlowId
    intent: Get a flow
    question: What steps and settings does a specific flow have?
  - id: postV2AccountsByAccountIdFlowsByFlowIdPublish
    intent: Publish a flow
    question: How do I make a flow live for users?
  - id: postV2AccountsByAccountIdFlowsByFlowIdUnpublish
    intent: Unpublish a flow
    question: How do I take a flow off the site without deleting it?
  phrasing_ops: 4
  slug: appcues-flows-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Groups API from Appcues — 2 operation(s) for groups.
  name: Appcues Groups API
  phrasing_intents:
  - id: getV2AccountsByAccountIdGroupsByGroupIdProfile
    intent: Get a group's profile
    question: What are the details of a group in my account?
  - id: patchV2AccountsByAccountIdGroupsByGroupIdProfile
    intent: Update a group's profile
    question: How do I rename a group or change its description?
  - id: patchV2AccountsByAccountIdGroupsByGroupIdUsers
    intent: Add or remove users from a group
    question: How do I add a user to a group?
  phrasing_ops: 3
  slug: appcues-groups-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Imports API from Appcues — 3 operation(s) for imports.
  name: Appcues Imports API
  phrasing_intents:
  - id: postV2AccountsByAccountIdImportProfiles
    intent: Bulk import user profiles
    question: How do I load a batch of user profiles into my account?
  - id: postV2AccountsByAccountIdImportGroups
    intent: Bulk import groups
    question: How do I bulk load my user groups?
  - id: postV2AccountsByAccountIdImportEvents
    intent: Bulk import events
    question: How do I import a batch of events into my account?
  phrasing_ops: 3
  slug: appcues-imports-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Jobs API from Appcues — 2 operation(s) for jobs.
  name: Appcues Jobs API
  phrasing_intents:
  - id: getV2AccountsByAccountIdJobs
    intent: List offline jobs
    question: Which offline jobs have run in my account?
  - id: getV2AccountsByAccountIdJobsByJobId
    intent: Get an offline job
    question: Has a specific background job finished?
  phrasing_ops: 2
  slug: appcues-jobs-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Launchpads API from Appcues — 4 operation(s) for launchpads.
  name: Appcues Launchpads API
  phrasing_intents:
  - id: getV2AccountsByAccountIdLaunchpads
    intent: List launchpads
    question: Which launchpads exist in my account?
  - id: getV2AccountsByAccountIdLaunchpadsByLaunchpadId
    intent: Get a launchpad
    question: What is configured on a particular launchpad?
  - id: postV2AccountsByAccountIdLaunchpadsByLaunchpadIdPublish
    intent: Publish a launchpad
    question: How do I make a launchpad live for users?
  - id: postV2AccountsByAccountIdLaunchpadsByLaunchpadIdUnpublish
    intent: Unpublish a launchpad
    question: How do I take a launchpad offline?
  phrasing_ops: 4
  slug: appcues-launchpads-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Mobile API from Appcues — 4 operation(s) for mobile.
  name: Appcues Mobile API
  phrasing_intents:
  - id: getV2AccountsByAccountIdMobile
    intent: List mobile experiences
    question: Which mobile onboarding experiences are configured for my account?
  - id: getV2AccountsByAccountIdMobileByMobileId
    intent: Get a mobile experience
    question: What are the settings of one mobile experience?
  - id: postV2AccountsByAccountIdMobileByMobileIdPublish
    intent: Publish a mobile experience
    question: How do I publish a mobile onboarding experience?
  - id: postV2AccountsByAccountIdMobileByMobileIdUnpublish
    intent: Unpublish a mobile experience
    question: How do I take a mobile experience offline?
  phrasing_ops: 4
  slug: appcues-mobile-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Pins API from Appcues — 4 operation(s) for pins.
  name: Appcues Pins API
  phrasing_intents:
  - id: getV2AccountsByAccountIdPins
    intent: List pins
    question: Which pins are set up in my account?
  - id: getV2AccountsByAccountIdPinsByPinId
    intent: Get a pin
    question: What are the settings of one pin?
  - id: postV2AccountsByAccountIdPinsByPinIdPublish
    intent: Publish a pin
    question: How do I make a pin live for users?
  - id: postV2AccountsByAccountIdPinsByPinIdUnpublish
    intent: Unpublish a pin
    question: How do I hide a pin from users?
  phrasing_ops: 4
  slug: appcues-pins-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Segments API from Appcues — 5 operation(s) for segments.
  name: Appcues Segments API
  phrasing_intents:
  - id: getV2AccountsByAccountIdSegments
    intent: List segments
    question: Which segments exist in my Appcues account?
  - id: postV2AccountsByAccountIdSegments
    intent: Create a segment
    question: How do I create a new segment to target users?
  - id: getV2AccountsByAccountIdSegmentsBySegmentId
    intent: Get a segment
    question: What are the conditions of a specific segment?
  - id: patchV2AccountsByAccountIdSegmentsBySegmentId
    intent: Update a segment
    question: Can I change the conditions of an existing segment?
  - id: deleteV2AccountsByAccountIdSegmentsBySegmentId
    intent: Delete a segment
    question: How do I delete a segment I no longer use?
  - id: postV2AccountsByAccountIdSegmentsBySegmentIdAddUserIds
    intent: Add users to a segment
    question: How do I add specific users to a segment?
  - id: postV2AccountsByAccountIdSegmentsBySegmentIdRemoveUserIds
    intent: Remove users from a segment
    question: How do I take users out of a segment?
  - id: postV2AccountsByAccountIdSegmentsBySegmentIdSegmentMembershipExport
    intent: Export segment membership
    question: Can I download the user IDs in a segment?
  phrasing_ops: 8
  slug: appcues-segments-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Tags API from Appcues — 2 operation(s) for tags.
  name: Appcues Tags API
  phrasing_intents:
  - id: getV2AccountsByAccountIdTags
    intent: List tags on an account
    question: What tags are set on my Appcues account?
  - id: getV2AccountsByAccountIdTagsByTagId
    intent: Get one tag
    question: How do I look up a single tag by its ID?
  phrasing_ops: 2
  slug: appcues-tags-api
- baseURL: https://api.appcues.com
  baseurl_source: declared
  description: The Users API from Appcues — 1 operation(s) for users.
  name: Appcues Users API
  phrasing_intents:
  - id: getV2AccountsByAccountIdUsersByUserIdProfile
    intent: Get a user's profile
    question: How do I look up a user's profile in Appcues?
  - id: patchV2AccountsByAccountIdUsersByUserIdProfile
    intent: Update a user's profile
    question: How do I update a user's profile fields?
  - id: deleteV2AccountsByAccountIdUsersByUserIdProfile
    intent: Delete a user's profile
    question: Can I clear a user's profile data from Appcues?
  phrasing_ops: 3
  slug: appcues-users-api
artifact_total: 36
collections:
- collection_type: open
  name: Appcues Public Banners API
  slug: open-appcues-banners-api
- collection_type: open
  name: Appcues Public Banners Events API
  slug: open-appcues-events-api
- collection_type: open
  name: Appcues Public Banners Exports API
  slug: open-appcues-exports-api
- collection_type: open
  name: Appcues Public Banners Flows API
  slug: open-appcues-flows-api
- collection_type: open
  name: Appcues Public Banners Groups API
  slug: open-appcues-groups-api
- collection_type: open
  name: Appcues Public Banners Imports API
  slug: open-appcues-imports-api
- collection_type: open
  name: Appcues Public Banners Jobs API
  slug: open-appcues-jobs-api
- collection_type: open
  name: Appcues Public Banners Launchpads API
  slug: open-appcues-launchpads-api
- collection_type: open
  name: Appcues Public Banners Mobile API
  slug: open-appcues-mobile-api
- collection_type: open
  name: Appcues Public Banners Pins API
  slug: open-appcues-pins-api
- collection_type: open
  name: Appcues Public Banners Segments API
  slug: open-appcues-segments-api
- collection_type: open
  name: Appcues Public Banners Tags API
  slug: open-appcues-tags-api
- collection_type: open
  name: Appcues Public Banners Users API
  slug: open-appcues-users-api
- collection_type: open
  name: Appcues Public API
  slug: open-appcues
common:
- group: other
  href: https://artifacts.apis.io/appcues/capabilities/appcues-capability-edges.yml
  title: Appcues Business Capability Map
  type: CapabilityMap
  url: capabilities/appcues-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/appcues/agentic-access/appcues-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/appcues-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/appcues/security/appcues-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appcues-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appcues/authentication/appcues-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appcues-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/appcues
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/appcues
- group: company
  title: ''
  type: Website
  url: https://www.appcues.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.appcues.com/
- group: commercial
  href: https://artifacts.apis.io/appcues/plans/appcues-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appcues-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/appcues/rate-limits/appcues-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/appcues-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/appcues/finops/appcues-finops.yml
  title: ''
  type: FinOps
  url: finops/appcues-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.appcues.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appcues/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/appcues/ai-context
created: '2026-05-08'
description: Appcues is a product-led growth platform for in-app onboarding, announcements, surveys, and user engagement experiences.
finops:
- has_sources: true
  method: generated
  name: Appcues Finops
  primary_unit: ''
  service_category: Product
  slug: appcues-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/appcues.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.appcues.com over HTTP.
  name: Appcues MCP Server
  slug: appcues
modified: '2026-05-08'
name: Appcues
nav: Providers
network: true
overview: 'Appcues publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Banners API, Events API, Exports API, and 11 more. Tagged areas include Product, Onboarding, In-App Guidance, Analytics, and Customer Success.


  The Appcues catalog on APIs.io includes 1 Spectral governance ruleset.


  Appcues'' developer surface includes authentication, documentation, engineering blog, and 11 more developer resources.'
plans:
- name: Appcues Plans Pricing
  plan_count: 1
  slug: appcues-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 1
  name: Appcues Rate Limits
  slug: appcues-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Appcues API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: appcues-rules
score:
  band: thin
  composite: 26.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 28.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 29.5
    discoverability: 60.0
    operational_transparency: 9.5
  previous_composite: 26.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/appcues/appcues-2026-06-20T172312.png
security:
- kind: authentication
  name: Appcues Authentication
  slug: appcues-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Appcues Domain Security
  slug: appcues-domain-security
  summary_line: TLSv1.3 · DMARC
slug: appcues
tags:
- Product
- Onboarding
- In-App Guidance
- Analytics
- Customer Success
website: https://www.appcues.com/
---
