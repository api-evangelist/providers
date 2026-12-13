---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: ABC Trainerize Agentic Access
  operation_count: 19
  slug: trainerize-agentic-access
  summary_line: 19 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.trainerize.com/v03
  baseurl_source: declared
  description: Retrieve and modify client goals, habits, body stats, nutrition, and appointments.
  name: ABC Trainerize Client Data API
  slug: trainerize-client-data-api
- baseURL: https://api.trainerize.com/v03
  baseurl_source: declared
  description: Create, update, find, and manage clients, trainer assignment, tags, and groups.
  name: ABC Trainerize Clients API
  slug: trainerize-clients-api
- baseURL: https://api.trainerize.com/v03
  baseurl_source: declared
  description: Send in-app messages and upload attachments / meal-plan PDFs to clients.
  name: ABC Trainerize Messaging API
  slug: trainerize-messaging-api
- baseURL: https://api.trainerize.com/v03
  baseurl_source: declared
  description: Assign programs and workouts to clients - copy master programs, subscribe to main/add-on programs, and add training phases.
  name: ABC Trainerize Training API
  slug: trainerize-training-api
- baseURL: https://api.trainerize.com/v03
  baseurl_source: declared
  description: Register and manage webhook subscriptions for ABC Trainerize business events.
  name: ABC Trainerize Webhooks API
  slug: trainerize-webhooks-api
artifact_total: 18
collections:
- collection_type: open
  name: ABC Trainerize Client Data API
  slug: open-trainerize-client-data-api
- collection_type: open
  name: ABC Trainerize Client Data Clients API
  slug: open-trainerize-clients-api
- collection_type: open
  name: ABC Trainerize Client Data Messaging API
  slug: open-trainerize-messaging-api
- collection_type: open
  name: ABC Trainerize Client Data Training API
  slug: open-trainerize-training-api
- collection_type: open
  name: ABC Trainerize Client Data Webhooks API
  slug: open-trainerize-webhooks-api
- collection_type: open
  name: ABC Trainerize API
  slug: open-trainerize
common:
- group: company
  title: ''
  type: Blog
  url: https://www.trainerize.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.trainerize.com/blog/feed/
- group: other
  href: https://artifacts.apis.io/trainerize/capabilities/trainerize-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/trainerize-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/trainerize/agentic-access/trainerize-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trainerize-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/trainerize/security/trainerize-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trainerize-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/trainerize/authentication/trainerize-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trainerize-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/trainerize
- group: company
  title: ''
  type: Website
  url: https://www.trainerize.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.trainerize.com/hc/en-us/articles/37082084919060-Using-API-and-Webhooks-With-ABC-Trainerize
- group: commercial
  href: https://artifacts.apis.io/trainerize/plans/trainerize-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trainerize-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/trainerize/rate-limits/trainerize-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/trainerize-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/trainerize/finops/trainerize-finops.yml
  title: ''
  type: FinOps
  url: finops/trainerize-finops.yml
created: '2026-07-12'
description: ABC Trainerize is a personal-training and fitness-coaching software platform for trainers, studios, and gyms - online training, workout programming, nutrition and meal planning, habit and goal tracking, in-app messaging, and a custom-branded client app. Its partner API (Studio and Enterprise plans) lets integrators add, modify, and retrieve client data - clients, programs and workouts, goals, habits, body stats, nutrition, appointments, tags, and groups - and register webhooks for business events. ABC Trainerize is a product of ABC Fitness Solutions, which acquired Trainerize in 2021.
finops:
- has_sources: true
  method: generated
  name: ABC Trainerize Finops
  primary_unit: ''
  service_category: Fitness and Coaching Software (SaaS)
  slug: trainerize-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/trainerize.png
layout: provider
modified: '2026-10-06'
name: ABC Trainerize
nav: Providers
network: true
overview: 'ABC Trainerize publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Client Data API, Clients API, Messaging API, and 2 more. Tagged areas include Fitness, Personal Training, Coaching, Fitness Software, and Client Management.


  The ABC Trainerize catalog on APIs.io includes 1 Spectral governance ruleset.


  ABC Trainerize''s developer surface includes engineering blog, authentication, documentation, and 9 more developer resources.'
plans:
- name: ABC Trainerize Plans Pricing
  plan_count: 4
  slug: trainerize-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 3
  name: ABC Trainerize Rate Limits
  slug: trainerize-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: ABC Trainerize API Rules
  rule_count: 61
  severity_counts:
    error: 56
    hint: 0
    info: 3
    warn: 2
  slug: trainerize-rules
score:
  band: thin
  composite: 26.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 26.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.26
  coverage:
    artifact_dirs: 17
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 44.1
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 26.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/trainerize/trainerize-2026-09-02T164110.png
security:
- kind: authentication
  name: ABC Trainerize Authentication
  slug: trainerize-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: ABC Trainerize Domain Security
  slug: trainerize-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trainerize
tags:
- Fitness
- Personal Training
- Coaching
- Fitness Software
- Client Management
- Software-as-a-Service
website: https://www.trainerize.com
---
