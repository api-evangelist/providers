---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Pushwoosh Agentic Access
  operation_count: 4
  slug: pushwoosh-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- description: Send push notifications, email, SMS and in-app messages to user audiences.
  name: Pushwoosh Messaging API
  slug: pushwoosh-messaging-api
- description: Register and manage devices and end-user profiles.
  name: Pushwoosh Devices & Users API
  slug: pushwoosh-devices-users-api
- description: Tags, filters and segments for dynamic audience targeting.
  name: Pushwoosh Audience & Segmentation API
  slug: pushwoosh-audience-segmentation-api
- description: Read campaign and message performance statistics.
  name: Pushwoosh Statistics API
  slug: pushwoosh-statistics-api
- baseURL: https://api.pushwoosh.com
  baseurl_source: declared
  description: The Messages API from Pushwoosh — 4 operation(s) for messages.
  name: Pushwoosh Messages API
  phrasing_intents:
  - id: createMessage
    intent: Create a message (deprecated)
    question: Can I still create a message with the older createMessage endpoint?
  - id: createTargetedMessage
    intent: Send a targeted message
    question: How do I send a message to a specific user or group?
  - id: deleteMessage
    intent: Delete a queued message
    question: Can I delete a message that is still queued?
  - id: getMessageDetails
    intent: Get a message's details
    question: How do I see the details of a message I sent?
  phrasing_ops: 4
  slug: pushwoosh-messages-api
artifact_total: 15
collections:
- collection_type: open
  name: Pushwoosh Messaging Messages API
  slug: open-pushwoosh-messages-api
- collection_type: open
  name: Pushwoosh Messaging API
  slug: open-pushwoosh
common:
- group: agent
  href: https://artifacts.apis.io/pushwoosh/agentic-access/pushwoosh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pushwoosh-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pushwoosh/security/pushwoosh-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pushwoosh-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pushwoosh/security/pushwoosh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pushwoosh-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pushwoosh
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pushwoosh
- group: company
  title: ''
  type: Website
  url: https://www.pushwoosh.com/
- group: commercial
  href: https://artifacts.apis.io/pushwoosh/plans/pushwoosh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pushwoosh-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pushwoosh/rate-limits/pushwoosh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pushwoosh-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pushwoosh/finops/pushwoosh-finops.yml
  title: ''
  type: FinOps
  url: finops/pushwoosh-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.pushwoosh.com/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.pushwoosh.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.pushwoosh.com/blog/
- group: other
  href: https://artifacts.apis.io/pushwoosh/compliance/pushwoosh-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pushwoosh-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/pushwoosh/pushwoosh-flutter
created: '2026-05-08'
description: Pushwoosh is a customer engagement platform offering push notifications, in-app messaging, email, SMS, and Live Activities for mobile and web. Strong segmentation and journey-builder.
finops:
- has_sources: true
  method: generated
  name: Pushwoosh Finops
  primary_unit: ''
  service_category: Notifications
  slug: pushwoosh-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pushwoosh.png
layout: provider
mcp_servers:
- description: Remote MCP server at messaging-api.svc-nue.pushwoosh.com over HTTP.
  name: Pushwoosh MCP Server
  slug: pushwoosh
modified: '2026-05-08'
name: Pushwoosh
nav: Providers
network: true
overview: 'Pushwoosh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Messages API, and 4 more. Tagged areas include Notification, Push, Email, SMS, and Multi-Channel.


  The Pushwoosh catalog on APIs.io includes 1 Spectral governance ruleset.


  Pushwoosh''s developer surface includes engineering blog and 13 more developer resources.'
plans:
- name: Pushwoosh Plans Pricing
  plan_count: 1
  slug: pushwoosh-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 1
  name: Pushwoosh Rate Limits
  slug: pushwoosh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Pushwoosh API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: pushwoosh-rules
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.04
      facet: regulatory
      mean: 20.4
      score: 6.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.03
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 46.7
    developer_ergonomics: 17.9
    discoverability: 66.7
    operational_transparency: 9.5
  previous_composite: 25.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 6.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pushwoosh/pushwoosh-2026-06-20T192320.png
security:
- kind: domain-security
  name: Pushwoosh Domain Security
  slug: pushwoosh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pushwoosh Trust Center
  slug: pushwoosh-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: pushwoosh
tags:
- Notification
- Push
- Email
- SMS
- Multi-Channel
website: https://www.pushwoosh.com/
---
