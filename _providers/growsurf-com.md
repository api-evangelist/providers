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
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 64.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 1
  name: GrowSurf Agentic Access
  operation_count: 77
  slug: growsurf-com-agentic-access
  summary_line: 77 operations · 47 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.growsurf.com/v2
  baseurl_source: declared
  description: Affiliate transaction, commission, and payout operations.
  name: GrowSurf Affiliate Programs API
  slug: growsurf-com-affiliate-programs-api
- baseURL: https://api.growsurf.com/v2
  baseurl_source: declared
  description: Program analytics.
  name: GrowSurf Analytics API
  slug: growsurf-com-analytics-api
- baseURL: https://api.growsurf.com/v2
  baseurl_source: declared
  description: Program webhook configuration (create, update, delete, and test webhooks).
  name: GrowSurf Campaign Webhooks API
  slug: growsurf-com-campaign-webhooks-api
- baseURL: https://api.growsurf.com/v2
  baseurl_source: declared
  description: Program retrieval, listing, creation, updates, cloning, and configuration (design, emails, options, installation, and campaign rewards).
  name: GrowSurf Campaigns API
  slug: growsurf-com-campaigns-api
- baseURL: https://api.growsurf.com/v2
  baseurl_source: declared
  description: Participant reward retrieval and manual reward operations.
  name: GrowSurf Participant Rewards API
  slug: growsurf-com-participant-rewards-api
- baseURL: https://api.growsurf.com/v2
  baseurl_source: declared
  description: Program participant retrieval, creation, updates, deletion, and referral triggering.
  name: GrowSurf Participants API
  slug: growsurf-com-participants-api
- baseURL: https://api.growsurf.com/v2
  baseurl_source: declared
  description: Referral, invite, and participant email invite operations.
  name: GrowSurf Referrals and Invites API
  slug: growsurf-com-referrals-and-invites-api
- baseURL: https://api.growsurf.com/v2
  baseurl_source: declared
  description: The team bound to an API key or OAuth connection.
  name: GrowSurf Teams API
  slug: growsurf-com-teams-api
artifact_total: 26
asyncapis:
- description: ''
  name: Growsurf Com Webhooks
  slug: growsurf-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/growsurf-com/capabilities/growsurf-com-capability-edges.yml
  title: GrowSurf Business Capability Map
  type: CapabilityMap
  url: capabilities/growsurf-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/growsurf-com/agentic-access/growsurf-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/growsurf-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/growsurf-com/plans/growsurf-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/growsurf-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/growsurf-com/rules/growsurf-com-rules.yml
  title: ''
  type: Spectral
  url: rules/growsurf-com-rules.yml
- group: design
  href: https://artifacts.apis.io/growsurf-com/json-ld/growsurf-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/growsurf-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/growsurf-com/vocabulary/growsurf-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/growsurf-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/growsurf-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/growsurf-com/asyncapi/growsurf-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/growsurf-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/growsurf-com/data-model/growsurf-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/growsurf-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/growsurf-com/conventions/growsurf-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/growsurf-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/growsurf-com/conventions/growsurf-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/growsurf-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/growsurf-com/lifecycle/growsurf-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/growsurf-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/growsurf-com/lifecycle/growsurf-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/growsurf-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/growsurf-com/errors/growsurf-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/growsurf-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/growsurf-com/conformance/growsurf-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/growsurf-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/growsurf-com/llms/growsurf-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growsurf-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/growsurf-com/well-known/growsurf-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/growsurf-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/growsurf-com/hosts/growsurf-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growsurf-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/growsurf-com/vendors/growsurf-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/growsurf-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.growsurf.com/
- group: start
  title: ''
  type: SignUp
  url: https://app.growsurf.com/signup`
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.growsurf.com/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.growsurf.com/
- group: docs
  title: ''
  type: APIReference
  url: https://growsurf.com/developers/
- group: auth
  href: https://artifacts.apis.io/growsurf-com/authentication/growsurf-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/growsurf-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/growsurf-com/security/growsurf-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growsurf-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://growsurf.com/
created: '2026-11-10'
description: GrowSurf provides referral program software that turns patients, members, and customers into a low‑cost growth channel. It serves telehealth, fintech, insurance, and subscription apps, delivering up to 312% ROI and 15% of ARR from referrals. The platform offers 60+ integrations, a REST API, JavaScript library, and webhooks to automate referral tracking and rewards.
json_schemas:
- name: CampaignDesign
  property_count: 24
  slug: growsurf-com-campaign-design
- name: CampaignEmails
  property_count: 31
  slug: growsurf-com-campaign-emails
- name: CampaignOptions
  property_count: 19
  slug: growsurf-com-campaign-options
- name: Participant
  property_count: 45
  slug: growsurf-com-participant
- name: RecordTransactionRequest
  property_count: 25
  slug: growsurf-com-record-transaction-request
- name: Reward
  property_count: 24
  slug: growsurf-com-reward
jsonld:
- class_count: 120
  name: Growsurf Com Context
  property_count: 436
  slug: growsurf-com-context
layout: provider
modified: '2026-11-10'
name: GrowSurf
nav: Providers
network: true
overview: 'GrowSurf publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Affiliate Programs API, Analytics API, Campaign Webhooks API, and 5 more. Tagged areas include Referrals, Marketing, Software-as-a-Service, Healthcare, and Fintech.


  The GrowSurf catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GrowSurf''s developer surface includes signup flow, getting-started guide, documentation, API reference, authentication, and 22 more developer resources.'
plans:
- name: GrowSurf Plans Pricing
  plan_count: 10
  slug: growsurf-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: GrowSurf API Rules
  rule_count: 69
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 10
  slug: growsurf-com-rules
score:
  band: developing
  composite: 50.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 12.1
      score: 10.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 47.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.75
  coverage:
    artifact_dirs: 25
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 78.3
    developer_ergonomics: 41.3
    discoverability: 69.6
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/growsurf-com/growsurf-com-2026-12-08T213444.png
security:
- kind: authentication
  name: GrowSurf Authentication
  slug: growsurf-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GrowSurf Domain Security
  slug: growsurf-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: growsurf-com-add-and-email-participant
  slug: growsurf-com-add-and-email-participant
  url: https://artifacts.apis.io/growsurf-com/skills/growsurf-com-add-and-email-participant.md
- name: growsurf-com-create-campaign-with-options
  slug: growsurf-com-create-campaign-with-options
  url: https://artifacts.apis.io/growsurf-com/skills/growsurf-com-create-campaign-with-options.md
- name: growsurf-com-manage-affiliate-invites
  slug: growsurf-com-manage-affiliate-invites
  url: https://artifacts.apis.io/growsurf-com/skills/growsurf-com-manage-affiliate-invites.md
- name: growsurf-com-manage-campaign-webhooks
  slug: growsurf-com-manage-campaign-webhooks
  url: https://artifacts.apis.io/growsurf-com/skills/growsurf-com-manage-campaign-webhooks.md
- name: growsurf-com-referrals-and-invites
  slug: growsurf-com-referrals-and-invites
  url: https://artifacts.apis.io/growsurf-com/skills/growsurf-com-referrals-and-invites.md
slug: growsurf-com
tags:
- Referrals
- Marketing
- Software-as-a-Service
- Healthcare
- Fintech
- Company
website: https://growsurf.com/
---
