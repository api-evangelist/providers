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
  - '{''url'': ''https://tenfold.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.liveperson.com/ — a different registrable domain (tenfold.com -> liveperson.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
  score: 29.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tenfold.com
  baseurl_source: declared
  description: Call analytics, transcripts, keywords, and reports
  name: Tenfold Analytics API
  slug: tenfold-analytics-api
- baseURL: https://api.tenfold.com
  baseurl_source: declared
  description: OAuth 2.0 and JWT token issuance and authorization
  name: Tenfold Authentication API
  slug: tenfold-authentication-api
- baseURL: https://api.tenfold.com
  baseurl_source: declared
  description: Originate, query, control, and update calls
  name: Tenfold Calls API
  slug: tenfold-calls-api
- baseURL: https://api.tenfold.com
  baseurl_source: declared
  description: Contact list management (BETA)
  name: Tenfold Contact Lists API
  slug: tenfold-contact-lists-api
- baseURL: https://api.tenfold.com
  baseurl_source: declared
  description: Create, edit, and query CRM records and interactions
  name: Tenfold CRM Records API
  slug: tenfold-crm-records-api
- baseURL: https://api.tenfold.com
  baseurl_source: declared
  description: Organization data and integration health
  name: Tenfold Organizations API
  slug: tenfold-organizations-api
- baseURL: https://api.tenfold.com
  baseurl_source: declared
  description: Custom event tracking
  name: Tenfold Tracking API
  slug: tenfold-tracking-api
- baseURL: https://api.tenfold.com
  baseurl_source: declared
  description: Users, current-user profile, and settings
  name: Tenfold Users API
  slug: tenfold-users-api
artifact_total: 22
asyncapis:
- description: ''
  name: Tenfold Webhooks
  slug: tenfold-webhooks
collections:
- collection_type: open
  name: Tenfold Analytics API
  slug: open-tenfold-analytics-api
- collection_type: open
  name: Tenfold Analytics Authentication API
  slug: open-tenfold-authentication-api
- collection_type: open
  name: Tenfold Analytics Calls API
  slug: open-tenfold-calls-api
- collection_type: open
  name: Tenfold Analytics Contact Lists API
  slug: open-tenfold-contact-lists-api
- collection_type: open
  name: Tenfold Analytics CRM Records API
  slug: open-tenfold-crm-records-api
- collection_type: open
  name: Tenfold Analytics Organizations API
  slug: open-tenfold-organizations-api
- collection_type: open
  name: Tenfold Analytics Tracking API
  slug: open-tenfold-tracking-api
- collection_type: open
  name: Tenfold Analytics Users API
  slug: open-tenfold-users-api
common:
- group: auth
  href: https://artifacts.apis.io/tenfold/security/tenfold-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tenfold-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.liveperson.com/company/news/
- group: other
  title: LivePerson
  type: ParentCompany
  url: https://apis.io/providers/liveperson/
- group: other
  href: https://artifacts.apis.io/tenfold/capabilities/tenfold-capability-edges.yml
  title: Tenfold Business Capability Map
  type: CapabilityMap
  url: capabilities/tenfold-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tenfold/overlays/tenfold-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tenfold-openapi-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://tenfold.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apidocs.tenfold.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.tenfold.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tenfold.com/
- group: auth
  href: https://artifacts.apis.io/tenfold/authentication/tenfold-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tenfold-authentication.yml
- group: agent
  href: https://artifacts.apis.io/tenfold/mcp/tenfold-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/tenfold-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tenfold/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tenfold/asyncapi/tenfold-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/tenfold-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/tenfold/lifecycle/tenfold-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/tenfold-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/tenfold/llms/tenfold-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tenfold-llms.txt
created: '2026-07-17'
description: Tenfold (a LivePerson company) is a computer-telephony integration (CTI) platform — marketed as the "Customer Experience Cloud" — that connects phone systems and contact-center platforms with CRM and support systems. It surfaces the caller's CRM record on inbound and outbound calls, enables click-to-call, automatic call logging, call notes, and call recording, and connects leading CRMs (Salesforce, Microsoft Dynamics, ServiceNow, Oracle NetSuite, Zendesk, SugarCRM, Bullhorn) with major phone systems (Cisco, Avaya, Genesys, RingCentral, Webex Calling, 3CX, Mitel, and more). Its REST API originates and queries calls, controls recording, manages users and organizations, reads and writes CRM records, and returns call analytics, transcripts, and keyword extraction. Tenfold was acquired by LivePerson in October 2021.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/tenfold.png
layout: provider
modified: '2026-10-06'
name: Tenfold
nav: Providers
network: true
overview: 'Tenfold publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Analytics API, Authentication API, Calls API, and 5 more. Tagged areas include Company, CTI, Contact Center, Telephony, and CRM Integration.


  The Tenfold catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Tenfold''s developer surface includes engineering blog, API reference, documentation, authentication, and 11 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Tenfold API Rules
  rule_count: 50
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 2
  slug: tenfold-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.79
  coverage:
    artifact_dirs: 29
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 49.1
    developer_ergonomics: 41.3
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 30.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/tenfold/tenfold-2026-09-02T163056.png
security:
- kind: authentication
  name: Tenfold Authentication
  slug: tenfold-authentication
  summary_line: oauth2/http · 3 schemes
- kind: domain-security
  name: Tenfold Domain Security
  slug: tenfold-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Pull call analytics and transcripts
  slug: tenfold-call-analytics-and-transcripts
  url: https://artifacts.apis.io/tenfold/skills/tenfold-call-analytics-and-transcripts.md
- name: Click-to-call and log to CRM
  slug: tenfold-click-to-call-and-log
  url: https://artifacts.apis.io/tenfold/skills/tenfold-click-to-call-and-log.md
slug: tenfold
tags:
- Company
- CTI
- Contact Center
- Telephony
- CRM Integration
- Call Analytics
- Customer Experience
- Voice
website: https://tenfold.com/
---
