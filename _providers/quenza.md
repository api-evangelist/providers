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
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Quenza Agentic Access
  operation_count: 12
  slug: quenza-agentic-access
  summary_line: 12 operations · 8 acting
api_count: 1
apis:
- baseURL: https://developers.quenza.com/v1
  baseurl_source: declared
  description: The Clients API from Quenza — 4 operation(s) for clients.
  name: Quenza Clients API
  slug: quenza-clients-api
- baseURL: https://developers.quenza.com/v1
  baseurl_source: declared
  description: The Groups API from Quenza — 2 operation(s) for groups.
  name: Quenza Groups API
  slug: quenza-groups-api
- baseURL: https://developers.quenza.com/v1
  baseurl_source: declared
  description: The Members API from Quenza — 2 operation(s) for members.
  name: Quenza Members API
  slug: quenza-members-api
- baseURL: https://developers.quenza.com/v1
  baseurl_source: declared
  description: The Tasks API from Quenza — 1 operation(s) for tasks.
  name: Quenza Tasks API
  slug: quenza-tasks-api
artifact_total: 28
collections:
- collection_type: open
  name: Quenza ArchiveClient API
  slug: open-quenza-archiveclient-api
- collection_type: open
  name: Quenza ArchiveClient AttachGroupMembers API
  slug: open-quenza-attachgroupmembers-api
- collection_type: open
  name: Quenza ArchiveClient Clients API
  slug: open-quenza-clients-api
- collection_type: open
  name: Quenza ArchiveClient CreateClient API
  slug: open-quenza-createclient-api
- collection_type: open
  name: Quenza ArchiveClient CreateGroup API
  slug: open-quenza-creategroup-api
- collection_type: open
  name: Quenza ArchiveClient CreateMember API
  slug: open-quenza-createmember-api
- collection_type: open
  name: Quenza ArchiveClient Groups API
  slug: open-quenza-groups-api
- collection_type: open
  name: Quenza ArchiveClient ListClient API
  slug: open-quenza-listclient-api
- collection_type: open
  name: Quenza ArchiveClient ListMember API
  slug: open-quenza-listmember-api
- collection_type: open
  name: Quenza ArchiveClient ListTask API
  slug: open-quenza-listtask-api
- collection_type: open
  name: Quenza ArchiveClient Members API
  slug: open-quenza-members-api
- collection_type: open
  name: Quenza ArchiveClient ShowClient API
  slug: open-quenza-showclient-api
- collection_type: open
  name: Quenza ArchiveClient Tasks API
  slug: open-quenza-tasks-api
- collection_type: open
  name: Quenza ArchiveClient UnarchiveClient API
  slug: open-quenza-unarchiveclient-api
- collection_type: open
  name: Quenza ArchiveClient UpdateClient API
  slug: open-quenza-updateclient-api
- collection_type: open
  name: Quenza ArchiveClient UpdateMember API
  slug: open-quenza-updatemember-api
common:
- group: company
  title: ''
  type: Blog
  url: https://quenza.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://quenza.com/blog/feed/
- group: commercial
  title: ''
  type: Pricing
  url: https://quenza.com/pricing
- group: other
  href: https://artifacts.apis.io/quenza/capabilities/quenza-capability-edges.yml
  title: Quenza Business Capability Map
  type: CapabilityMap
  url: capabilities/quenza-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/quenza/agentic-access/quenza-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/quenza-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/quenza/security/quenza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quenza-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/quenza/authentication/quenza-authentication.yml
  title: ''
  type: Authentication
  url: authentication/quenza-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://quenza.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/quenza
- group: docs
  title: ''
  type: Documentation
  url: https://developers.quenza.com/docs/v1
- group: operate
  title: ''
  type: SupportKnowledgeBase
  url: https://help.quenza.com
- group: commercial
  href: https://artifacts.apis.io/quenza/plans/quenza-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quenza-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/quenza/rate-limits/quenza-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/quenza-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/quenza/finops/quenza-finops.yml
  title: ''
  type: FinOps
  url: finops/quenza-finops.yml
created: '2026-07-10'
description: Quenza is a digital care and client-engagement platform for coaches, therapists, and other helping professionals. Practitioners build activities - worksheets, exercises, psycho-education, intake forms, reflection prompts, and surveys - bundle them into timed pathways (care programs), and share them with clients through a branded client portal and mobile apps, then track responses, results, notes, tasks, and chat. Quenza exposes a documented public REST API (v1) for programmatically managing clients, team members, groups, and tasks, authenticated with a workspace Bearer token. API access is available on the Collective and Beyond plans; webhooks are available from the Growth plan up.
finops:
- has_sources: true
  method: generated
  name: Quenza Finops
  primary_unit: ''
  service_category: Practice Management and Client Engagement
  slug: quenza-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/quenza.png
layout: provider
modified: '2026-10-06'
name: Quenza
nav: Providers
network: true
overview: 'Quenza publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Clients API, Groups API, Members API, and 1 more. Tagged areas include Coaching, Therapy, Client Engagement, Digital Health, and Mental Health.


  The Quenza catalog on APIs.io includes 1 Spectral governance ruleset.


  Quenza''s developer surface includes engineering blog, pricing, authentication, documentation, and 10 more developer resources.'
plans:
- name: Quenza Plans Pricing
  plan_count: 9
  slug: quenza-plans-pricing
- name: Quenza Price Estimates
  plan_count: 0
  slug: quenza-price-estimates
random_paper: 20
rate_limits:
- limit_count: 4
  name: Quenza Rate Limits
  slug: quenza-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Quenza API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: quenza-rules
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.01
      facet: regulatory
      mean: 12.1
      score: 5.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.05
  coverage:
    artifact_dirs: 17
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 13.6
    contract_quality: 56.2
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/quenza/quenza-2026-09-02T152638.png
security:
- kind: authentication
  name: Quenza Authentication
  slug: quenza-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Quenza Domain Security
  slug: quenza-domain-security
  summary_line: TLSv1.3 · DMARC
slug: quenza
tags:
- Coaching
- Therapy
- Client Engagement
- Digital Health
- Mental Health
- Practice Management
- Positive Psychology
website: https://quenza.com
---
