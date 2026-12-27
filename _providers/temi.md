---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Temi Agentic Access
  operation_count: 17
  slug: temi-agentic-access
  summary_line: 17 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.robotemi.com/openapi/v1
  baseurl_source: declared
  description: Token verification.
  name: Temi Authentication API
  slug: temi-authentication-api
- baseURL: https://api.robotemi.com/openapi/v1
  baseurl_source: declared
  description: Robot inventory, map locations, and callable contacts.
  name: Temi Robots API
  slug: temi-robots-api
- baseURL: https://api.robotemi.com/openapi/v1
  baseurl_source: declared
  description: 'Use these endpoints to fetch the photos and videos that a robot records during camera steps. **Example** A hospital creates a `ward-round` sequence in Temi Center. The robot visits each bed and takes '
  name: Temi Sequence Media API
  slug: temi-sequence-media-api
- baseURL: https://api.robotemi.com/openapi/v1
  baseurl_source: declared
  description: Execute multi-step robot sequences.
  name: Temi Sequences API
  slug: temi-sequences-api
- baseURL: https://api.robotemi.com/openapi/v1
  baseurl_source: declared
  description: Use webhooks to receive a notification when an event occurs in your organization. For example, Temi notifies you when the media for an iteration is available. Register an HTTPS endpoint with [`POST /w
  name: Temi Webhooks API
  slug: temi-webhooks-api
artifact_total: 26
asyncapis:
- description: ''
  name: Temi Webhooks
  slug: temi-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/temi/agentic-access/temi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/temi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/temi/rules/temi-rules.yml
  title: ''
  type: Spectral
  url: rules/temi-rules.yml
- group: design
  href: https://artifacts.apis.io/temi/json-ld/temi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/temi-context.jsonld
- group: design
  href: https://artifacts.apis.io/temi/vocabulary/temi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/temi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/temi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/temi/asyncapi/temi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/temi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/temi/data-model/temi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/temi-data-model.yml
- group: design
  href: https://artifacts.apis.io/temi/conventions/temi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/temi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/temi/security/temi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/temi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/temi/lifecycle/temi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/temi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/temi/errors/temi-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/temi-error-codes.yml
- group: design
  href: https://artifacts.apis.io/temi/errors/temi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/temi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/temi/conformance/temi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/temi-conformance.yml
- group: other
  href: https://artifacts.apis.io/temi/overlays/temi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/temi-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/temi/well-known/temi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/temi-well-known.yml
- group: other
  href: https://artifacts.apis.io/temi/hosts/temi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/temi-hosts.yml
- group: other
  href: https://artifacts.apis.io/temi/vendors/temi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/temi-vendors.yml
- group: build
  href: https://artifacts.apis.io/temi/packages/temi-packages.yml
  title: ''
  type: SDKs
  url: packages/temi-packages.yml
- group: build
  href: https://artifacts.apis.io/temi/packages/temi-packages.yml
  title: ''
  type: Packages
  url: packages/temi-packages.yml
- group: auth
  href: https://artifacts.apis.io/temi/authentication/temi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/temi-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.robotemi.com/
- group: auth
  href: https://artifacts.apis.io/temi/security/temi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/temi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/temi/security/temi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/temi-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.robotemi.com/developers/
- group: start
  title: ''
  type: Login
  url: https://developer.robotemi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/robotemi/sdk/wiki
- group: docs
  title: ''
  type: APIReference
  url: https://openapi-docs.robotemi.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/robotemi
- group: operate
  title: ''
  type: Support
  url: https://www.robotemi.com/developer-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.robotemi.com/helpdesk/
- group: company
  title: ''
  type: Blog
  url: https://www.robotemi.com/blog/
- group: company
  title: ''
  type: Newsroom
  url: https://www.robotemi.com/press/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.robotemi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.robotemi.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.robotemi.com/privacy-policy/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/robotemi
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/robotemi/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/temirobot
created: '2026-12-23'
description: temi (robotemi) builds autonomous personal and service robots for healthcare, hospitality, retail, enterprise and delivery, sold as Robots as a Service. The temi platform combines autonomous navigation, mobility, video and audio with AI on an Android tablet, and developers build skills and apps for it with the temi Android SDK, publish them through the temi App Store (market.robotemi.com), and manage robots and apps via temi Center and the temi Developer Console.
image: https://robotemi.wpenginepowered.com/wp-content/uploads/2017/08/temiprofile.jpg
json_schemas:
- name: CreateWebhookRequest
  property_count: 3
  slug: temi-create-webhook-request
- name: PlaySequenceRequest
  property_count: 9
  slug: temi-play-sequence-request
- name: RobotStatus
  property_count: 7
  slug: temi-robot-status
- name: SequenceMediaTimeline
  property_count: 4
  slug: temi-sequence-media-timeline
- name: VerifyResponse
  property_count: 6
  slug: temi-verify-response
- name: Webhook
  property_count: 7
  slug: temi-webhook
jsonld:
- class_count: 37
  name: Temi Context
  property_count: 93
  slug: temi-context
layout: provider
modified: '2026-12-24'
name: Temi
nav: Providers
network: true
overview: 'Temi publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Authentication API, Robots API, Sequence Media API, and 2 more. Tagged areas include Company, Robotics, Service Robots, Healthcare, and Hospitality.


  The Temi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Temi''s developer surface includes authentication, documentation, API reference, support, engineering blog, YouTube channel, and 32 more developer resources.'
plans:
- name: Temi Plans Pricing
  plan_count: 0
  slug: temi-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: Temi Rate Limits
  slug: temi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Temi API Rules
  rule_count: 60
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 4
  slug: temi-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.79
      facet: regulatory
      mean: 12.1
      score: 24.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.7
  coverage:
    artifact_dirs: 26
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 81.7
    developer_ergonomics: 52.9
    discoverability: 67.9
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 24.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Temi Authentication
  slug: temi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Temi Domain Security
  slug: temi-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Temi Vulnerability Disclosure
  slug: temi-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 6
skills:
- name: fetch-sequence-media
  slug: temi-fetch-sequence-media
  url: https://artifacts.apis.io/temi/skills/temi-fetch-sequence-media.md
- name: temi-manage-webhooks
  slug: temi-manage-webhooks
  url: https://artifacts.apis.io/temi/skills/temi-manage-webhooks.md
- name: play-a-robot-sequence
  slug: temi-play-a-robot-sequence
  url: https://artifacts.apis.io/temi/skills/temi-play-a-robot-sequence.md
- name: temi-sequence-media-download
  slug: temi-sequence-media-download
  url: https://artifacts.apis.io/temi/skills/temi-sequence-media-download.md
- name: temi-sequence-run
  slug: temi-sequence-run
  url: https://artifacts.apis.io/temi/skills/temi-sequence-run.md
- name: subscribe-to-media-ready-webhooks
  slug: temi-subscribe-to-media-ready-webhooks
  url: https://artifacts.apis.io/temi/skills/temi-subscribe-to-media-ready-webhooks.md
slug: temi
tags:
- Company
- Robotics
- Service Robots
- Healthcare
- Hospitality
- Android SDK
- Autonomous Navigation
- Telepresence
website: https://www.robotemi.com/
---
