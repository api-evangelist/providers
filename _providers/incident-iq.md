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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: RESTful API for the Incident IQ K-12 ITSM and asset management platform. Resources include tickets, assets, users, locations, views, and categories. Requests require SiteId, Authorization (bearer toke
  name: Incident IQ API v1.0
  slug: incident-iq-api-v10
artifact_total: 4
asyncapis:
- description: ''
  name: Incident Iq Webhooks
  slug: incident-iq-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.incidentiq.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apihub.incidentiq.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apihub.incidentiq.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apihub.incidentiq.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.incidentiq.com/platform/api
- group: operate
  title: ''
  type: Support
  url: https://www.incidentiq.com/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.incidentiq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.incidentiq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.incidentiq.com/pricing
- group: start
  title: ''
  type: Login
  url: https://login.incidentiq.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.incidentiq.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.incidentiq.com/terms-of-use
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.incidentiq.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.incidentiq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/incidentiq
- group: auth
  href: https://artifacts.apis.io/incident-iq/authentication/incident-iq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/incident-iq-authentication.yml
- group: design
  href: https://artifacts.apis.io/incident-iq/lifecycle/incident-iq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/incident-iq-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/incident-iq/conventions/incident-iq-conventions.yml
  title: ''
  type: Conventions
  url: conventions/incident-iq-conventions.yml
- group: design
  href: https://artifacts.apis.io/incident-iq/asyncapi/incident-iq-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/incident-iq-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/incident-iq/well-known/incident-iq-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/incident-iq-well-known.yml
- group: auth
  href: https://artifacts.apis.io/incident-iq/security/incident-iq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incident-iq-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/incident-iq/llms/incident-iq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incident-iq-llms.txt
- group: other
  href: https://artifacts.apis.io/incident-iq/privacy/incident-iq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/incident-iq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/incident-iq/compliance/incident-iq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/incident-iq-compliance.yml
created: '2026-07-17'
description: Incident IQ is a K-12-purpose-built IT service management (ITSM) and asset management platform used by school districts to run help desk ticketing, device and technology asset tracking, facilities and HR service delivery, and operational analytics. Its RESTful API (v1.0) lets districts and partners build custom integrations across the district ecosystem — connecting billing and ticketing, pushing tickets to third-party service providers, exporting analytics to visualization tools, and syncing systems. Requests are authenticated with SiteId, Authorization, and Client (ApiClient) headers issued from Administration > Developer Tools, and events can be pushed to external systems via rule-triggered webhooks.
image: https://www.incidentiq.com/
layout: provider
modified: '2026-07-19'
name: Incident IQ
nav: Providers
network: true
overview: 'Incident IQ is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, EdTech, ITSM, Asset Management, and Help Desk.


  The Incident IQ catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Incident IQ''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, authentication, and 17 more developer resources.'
random_paper: 29
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 18.4
      score: 11.5
      weight: 0.15
    base: 36.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.58
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 35.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/incident-iq/incident-iq-2026-07-25T222224.png
security:
- kind: authentication
  name: Incident IQ Authentication
  slug: incident-iq-authentication
  summary_line: http/oauth1 · 4 schemes
- kind: domain-security
  name: Incident IQ Domain Security
  slug: incident-iq-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: incident-iq
tags:
- Company
- EdTech
- ITSM
- Asset Management
- Help Desk
- Ticketing
- K-12
- Education
- Webhook
- REST
website: https://www.incidentiq.com/
---
