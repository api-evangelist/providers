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
- acting_count: 20
  human_in_the_loop: 0
  name: TaskCall Agentic Access
  operation_count: 24
  slug: taskcall-agentic-access
  summary_line: 24 operations · 20 acting
api_count: 1
apis:
- description: 'REST API for creating, updating, and managing incidents in TaskCall. Authentication uses API keys passed in the Authorization header as "Authorization: token <api_key>", with optional IP allowlisting '
  name: TaskCall Incidents API
  slug: incidents-api
- baseURL: https://incidents-api.taskcallapp.com
  baseurl_source: declared
  description: The Components API from TaskCall — 1 operation(s) for components.
  name: TaskCall Components API
  slug: taskcall-components-api
- baseURL: https://incidents-api.taskcallapp.com
  baseurl_source: declared
  description: The Incidents API from TaskCall — 23 operation(s) for incidents.
  name: TaskCall Incidents API
  slug: taskcall-incidents-api
artifact_total: 11
collections:
- collection_type: open
  name: TaskCall Incidents Components API
  slug: open-taskcall-components-api
- collection_type: open
  name: TaskCall Components Incidents API
  slug: open-taskcall-incidents-api
- collection_type: open
  name: TaskCall Incidents API
  slug: open-taskcall
common:
- group: company
  title: ''
  type: Blog
  url: https://taskcallapp.com/blog
- group: other
  href: https://artifacts.apis.io/taskcall/capabilities/taskcall-capability-edges.yml
  title: TaskCall Business Capability Map
  type: CapabilityMap
  url: capabilities/taskcall-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/taskcall/agentic-access/taskcall-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/taskcall-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/taskcall/security/taskcall-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/taskcall-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/taskcall/security/taskcall-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taskcall-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/taskcall/authentication/taskcall-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taskcall-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taskcallapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/taskcall
- group: company
  title: ''
  type: Website
  url: https://taskcallapp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.taskcallapp.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://taskcallapp.com/pricing/
- group: start
  title: ''
  type: Signup
  url: https://app.us.taskcallapp.com/signup
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.taskcallapp.com/llms.txt
- group: other
  href: https://artifacts.apis.io/taskcall/compliance/taskcall-compliance.yml
  title: ''
  type: Attestations
  url: compliance/taskcall-compliance.yml
created: '2026-05-11'
description: TaskCall is an incident management and on-call alerting platform for DevOps, SRE, and IT teams that centralizes alerts from monitoring tools, manages on-call schedules, escalation policies, status pages, and post-incident analysis. The platform provides automated incident triggers, integrations with monitoring and ITSM tools, and IP-restricted API key access. TaskCall exposes a REST API for managing incidents and related resources using token-based authentication.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/taskcall.png
layout: provider
modified: '2026-10-06'
name: TaskCall
nav: Providers
network: true
overview: 'TaskCall publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Components API, Incidents API, and 1 more. Tagged areas include Incident Management, On-Call, Alerting, DevOps, and SRE.


  The TaskCall catalog on APIs.io includes 1 Spectral governance ruleset.


  TaskCall''s developer surface includes engineering blog, authentication, documentation, pricing, signup flow, and 9 more developer resources.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: TaskCall API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: taskcall-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.55
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 13.6
    contract_quality: 53.3
    developer_ergonomics: 23.3
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/taskcall/taskcall-2026-06-20T194924.png
security:
- kind: authentication
  name: TaskCall Authentication
  slug: taskcall-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TaskCall Domain Security
  slug: taskcall-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: TaskCall Trust Center
  slug: taskcall-trust-center
  summary_line: SOC 2, HIPAA
slug: taskcall
tags:
- Incident Management
- On-Call
- Alerting
- DevOps
- SRE
- ITSM
website: https://taskcallapp.com/
---
