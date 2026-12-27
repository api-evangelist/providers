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
  - '{''url'': ''https://www.squadcast.com'', ''status'': 301, ''note'': ''declared website redirects to https://www.solarwinds.com/it-incident-response-software — a different registrable domain (squadcast.com -> solarwinds.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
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
    operation_distinctiveness: distinct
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
  score: 18.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Squadcast Agentic Access
  operation_count: 13
  slug: squadcast-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- description: Public REST API for managing incidents, services, on-call schedules, escalation policies, users, and teams in Squadcast. Authentication uses HTTP Bearer access tokens exchanged from a refresh token at
  name: Squadcast Public API
  slug: public-api
- baseURL: https://api.squadcast.com
  baseurl_source: declared
  description: Token exchange endpoints
  name: Squadcast Authentication API
  phrasing_intents:
  - id: getAccessToken
    intent: Exchange a refresh token for an access token
    question: How do I get a bearer access token for the Squadcast API?
  phrasing_ops: 1
  slug: squadcast-authentication-api
- baseURL: https://api.squadcast.com
  baseurl_source: declared
  description: Incident lifecycle and bulk operations
  name: Squadcast Incidents API
  phrasing_intents:
  - id: getIncidentById
    intent: Get an incident's details
    question: What happened in a particular incident?
  - id: acknowledgeIncident
    intent: Acknowledge an incident
    question: How do I acknowledge an incident I've been paged on?
  - id: resolveIncident
    intent: Resolve an incident
    question: How do I close an incident and record why?
  - id: listIncidentEvents
    intent: List an incident's event timeline
    question: What has happened on an incident so far?
  - id: reassignIncident
    intent: Reassign an incident
    question: How do I hand an incident off to someone else?
  - id: updateIncidentPriority
    intent: Change an incident's priority
    question: How do I raise or lower the priority of one incident?
  - id: bulkAcknowledgeIncidents
    intent: Acknowledge many incidents at once
    question: Can I acknowledge up to 100 incidents in one call?
  - id: bulkResolveIncidents
    intent: Resolve many incidents at once
    question: Can I resolve up to 100 incidents in a single request?
  phrasing_ops: 11
  slug: squadcast-incidents-api
- baseURL: https://api.squadcast.com
  baseurl_source: declared
  description: Incident creation request status
  name: Squadcast Requests API
  phrasing_intents:
  - id: getRequestStatus
    intent: Check incident creation request status
    question: Has my incident creation request been processed yet?
  phrasing_ops: 1
  slug: squadcast-requests-api
artifact_total: 12
collections:
- collection_type: open
  name: Squadcast Public Authentication API
  slug: open-squadcast-authentication-api
- collection_type: open
  name: Squadcast Public Authentication Incidents API
  slug: open-squadcast-incidents-api
- collection_type: open
  name: Squadcast Public Authentication Requests API
  slug: open-squadcast-requests-api
- collection_type: open
  name: Squadcast Public API
  slug: open-squadcast
common:
- group: other
  href: https://artifacts.apis.io/squadcast/capabilities/squadcast-capability-edges.yml
  title: Squadcast Business Capability Map
  type: CapabilityMap
  url: capabilities/squadcast-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/squadcast/agentic-access/squadcast-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/squadcast-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/squadcast/security/squadcast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squadcast-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/squadcast/authentication/squadcast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/squadcast-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SquadcastHub
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/squadcast
- group: company
  title: ''
  type: Website
  url: https://www.squadcast.com
- group: docs
  title: ''
  type: Documentation
  url: https://support.squadcast.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.squadcast.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://app.squadcast.com/signup
- group: company
  title: ''
  type: Blog
  url: https://squadcast.com/blog/rss.xml
created: '2026-05-11'
description: Squadcast (now part of SolarWinds Incidents Cloud) is an end-to-end incident response and on-call management platform that helps SRE and DevOps teams detect, respond to, and learn from incidents with on-call schedules, escalation policies, runbooks, status pages, and post-incident reviews. Squadcast's public API provides programmatic access to incidents, services, schedules, escalation policies, and users using OAuth bearer token authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/squadcast.png
layout: provider
modified: '2026-05-11'
name: Squadcast
nav: Providers
network: true
overview: 'Squadcast publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Authentication API, Incidents API, Requests API, and 1 more. Tagged areas include Incident Response, On-Call Management, DevOps, SRE, and Alerting.


  The Squadcast catalog on APIs.io includes 1 Spectral governance ruleset.


  Squadcast''s developer surface includes authentication, documentation, pricing, signup flow, engineering blog, and 6 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Squadcast API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 1
  slug: squadcast-rules
score:
  band: thin
  composite: 28.4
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
    base: 30.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.42
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 13.6
    contract_quality: 56.2
    developer_ergonomics: 17.4
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 28.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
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
screenshot: https://apis.io/screenshots/squadcast/squadcast-2026-06-20T194432.png
security:
- kind: authentication
  name: Squadcast Authentication
  slug: squadcast-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Squadcast Domain Security
  slug: squadcast-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: squadcast
tags:
- Incident Response
- On-Call Management
- DevOps
- SRE
- Alerting
- Incident Management
website: https://www.squadcast.com
---
