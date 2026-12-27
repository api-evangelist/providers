---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://meeting.zoho.com/api/v2
  baseurl_source: declared
  description: 'REST API for creating, updating, and reporting on Zoho Meeting sessions and Zoho Webinar events, including registrants, recordings, and meeting links. Requests are authenticated with OAuth 2.0 access '
  name: Zoho Meeting REST API
  slug: rest-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/zoho-meeting/capabilities/zoho-meeting-capability-edges.yml
  title: Zoho Meeting Business Capability Map
  type: CapabilityMap
  url: capabilities/zoho-meeting-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/zoho-meeting/plans/zoho-meeting-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zoho-meeting-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zoho-meeting/rules/zoho-meeting-rules.yml
  title: ''
  type: Spectral
  url: rules/zoho-meeting-rules.yml
- group: design
  href: https://artifacts.apis.io/zoho-meeting/json-ld/zoho-meeting-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zoho-meeting-context.jsonld
- group: design
  href: https://artifacts.apis.io/zoho-meeting/vocabulary/zoho-meeting-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zoho-meeting-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/zoho-meeting/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/zoho-meeting/data-model/zoho-meeting-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zoho-meeting-data-model.yml
- group: design
  href: https://artifacts.apis.io/zoho-meeting/conventions/zoho-meeting-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zoho-meeting-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.zoho.com/compliance.html
- group: auth
  href: https://artifacts.apis.io/zoho-meeting/security/zoho-meeting-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/zoho-meeting-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://bugbounty.zohocorp.com/bb/info
- group: auth
  href: https://artifacts.apis.io/zoho-meeting/authentication/zoho-meeting-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zoho-meeting-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zoho-meeting/scopes/zoho-meeting-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zoho-meeting-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://us.zohostatus.com/
- group: design
  href: https://artifacts.apis.io/zoho-meeting/lifecycle/zoho-meeting-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zoho-meeting-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zoho-meeting/conformance/zoho-meeting-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zoho-meeting-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zoho-meeting/llms/zoho-meeting-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zoho-meeting-llms.txt
- group: auth
  href: https://artifacts.apis.io/zoho-meeting/well-known/zoho-meeting-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/zoho-meeting-security.txt
- group: agent
  href: https://artifacts.apis.io/zoho-meeting/well-known/zoho-meeting-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zoho-meeting-well-known.yml
- group: other
  href: https://artifacts.apis.io/zoho-meeting/hosts/zoho-meeting-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zoho-meeting-hosts.yml
- group: build
  href: https://artifacts.apis.io/zoho-meeting/integrations/zoho-meeting-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/zoho-meeting-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/zoho-meeting/vendors/zoho-meeting-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zoho-meeting-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.zoho.com/signup.html
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zoho.com/zia/developers/
- group: auth
  href: https://artifacts.apis.io/zoho-meeting/security/zoho-meeting-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zoho-meeting-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zoho-meeting/security/zoho-meeting-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zoho-meeting-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zoho
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/showcase/zoho-meeting
- group: company
  title: ''
  type: Website
  url: https://www.zoho.com/meeting/
- group: docs
  title: ''
  type: Documentation
  url: https://www.zoho.com/meeting/api-integration.html
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zoho.com/meeting/pricing.html
- group: start
  title: ''
  type: Signup
  url: https://www.zoho.com/meeting/signup.html
- group: company
  title: ''
  type: Blog
  url: https://www.zoho.com/meeting/blog/feed/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.zoho.com/meeting/api-integration/getting-started.html
- group: operate
  title: ''
  type: Support
  url: https://help.zoho.com/portal/en/kb/meeting
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zoho.com/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zoho.com/privacy.html
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.zoho.com/meeting/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-11'
description: Zoho Meeting is an online meeting, video conferencing, and webinar platform from Zoho that lets teams host secure meetings, presentations, and recorded webinars from any device. The Zoho Meeting REST API enables programmatic scheduling, management, and reporting of meetings and webinars, including registrant handling and session lifecycle. Authentication uses Zoho's OAuth 2.0 (Zoho-oauthtoken) with domain-specific API endpoints.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/zoho-meeting.png
json_schemas:
- name: GetApiV2ZsoidWebinarJsonResponse
  property_count: 2
  slug: zoho-meeting-get-api-v2-zsoid-webinar-json-response
- name: GetApiV2ZsoidWebinarWebinarkeyJsonResponse
  property_count: 1
  slug: zoho-meeting-get-api-v2-zsoid-webinar-webinarkey-json-response
- name: GetZsoidWebinarWebinarkeyJsonResponse
  property_count: 20
  slug: zoho-meeting-get-zsoid-webinar-webinarkey-json-response
- name: PostApiV2ZsoidSessionsJsonResponse
  property_count: 1
  slug: zoho-meeting-post-api-v2-zsoid-sessions-json-response
- name: PostZsoidSessionsJsonRequest
  property_count: 7
  slug: zoho-meeting-post-zsoid-sessions-json-request
- name: PostZsoidSessionsJsonResponse
  property_count: 16
  slug: zoho-meeting-post-zsoid-sessions-json-response
jsonld:
- class_count: 19
  name: Zoho Meeting Context
  property_count: 41
  slug: zoho-meeting-context
layout: provider
modified: '2026-11-25'
name: Zoho Meeting
nav: Providers
network: true
overview: 'Zoho Meeting is listed with 1 API on the [APIs.io](https://apis.io/) network: REST API. Tagged areas include Online Meetings, Video Conferencing, Webinars, Collaboration, and Zoho.


  The Zoho Meeting catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Zoho Meeting''s developer surface includes authentication, signup flow, documentation, pricing, engineering blog, getting-started guide, support, and 30 more developer resources.'
plans:
- name: Zoho Meeting Plans Pricing
  plan_count: 1
  slug: zoho-meeting-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Zoho Meeting Rate Limits
  slug: zoho-meeting-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Zoho Meeting API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: zoho-meeting-rules
scopes:
- name: Zoho Meeting Scopes
  scope_count: 9
  slug: zoho-meeting-scopes
  summary_line: 9 scopes
score:
  band: developing
  composite: 51.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 46.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.61
  coverage:
    artifact_dirs: 26
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 57.6
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 51.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zoho-meeting/zoho-meeting-2026-06-20T201943.png
security:
- kind: authentication
  name: Zoho Meeting Authentication
  slug: zoho-meeting-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zoho Meeting Domain Security
  slug: zoho-meeting-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Zoho Meeting Vulnerability Disclosure
  slug: zoho-meeting-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Zoho Meeting Trust Center
  slug: zoho-meeting-trust-center
  summary_line: SOC 1, SOC 2, ISO/IEC 27001, ISO/IEC 27002, ISO/IEC 27017, ISO/IEC 27018, ISO/IEC 27701, ISO/IEC 20000, CSA STAR, HIPAA, GDPR
skill_count: 2
skills:
- name: zoho-meeting-run-webinar
  slug: zoho-meeting-run-webinar
  url: https://artifacts.apis.io/zoho-meeting/skills/zoho-meeting-run-webinar.md
- name: zoho-meeting-schedule-meeting
  slug: zoho-meeting-schedule-meeting
  url: https://artifacts.apis.io/zoho-meeting/skills/zoho-meeting-schedule-meeting.md
slug: zoho-meeting
tags:
- Online Meetings
- Video Conferencing
- Webinars
- Collaboration
- Zoho
website: https://www.zoho.com/meeting/
---
