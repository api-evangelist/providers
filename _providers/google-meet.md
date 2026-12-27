---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Google Meet Agentic Access
  operation_count: 24
  slug: google-meet-agentic-access
  summary_line: 24 operations · 7 acting
api_count: 1
apis:
- baseURL: https://meet.googleapis.com
  baseurl_source: declared
  description: The Spaces API from Google Meet — 1 operation(s) for spaces.
  name: Google Meet Spaces API
  phrasing_intents:
  - id: meet.spaces.create
    intent: Create a meeting space
    question: How do I create a new Google Meet space for a recurring meeting?
  - id: meet.spaces.endActiveConference
    intent: End the active conference in a space
    question: How do I end the live meeting in a space?
  - id: meet.spaces.patch
    intent: Update a meeting space
    question: How do I change the configuration of an existing meeting space?
  - id: meet.spaces.get
    intent: Get a meeting space
    question: What are the details of a meeting space?
  - id: meet.spaces.members.list
    intent: List members of a meeting space
    question: Who is a member of a meeting space?
  - id: meet.spaces.members.create
    intent: Add a member to a meeting space
    question: How do I invite someone to a meeting space?
  - id: meet.spaces.members.patch
    intent: Update a member's role in a space
    question: How do I change a member's role in a meeting space?
  - id: meet.spaces.members.delete
    intent: Remove a member from a meeting space
    question: How do I remove someone from a meeting space?
  phrasing_ops: 10
  slug: google-meet-spaces-api
- baseURL: https://meet.googleapis.com
  baseurl_source: declared
  description: The ConferenceRecords API from Google Meet — 14 operation(s) for conferencerecords.
  name: Google Meet Conference Records API
  phrasing_intents:
  - id: meet.conferenceRecords.get
    intent: Get a conference record
    question: Can I look up a recorded Meet conference by its ID?
  - id: meet.conferenceRecords.list
    intent: List conference records
    question: Which recorded conferences exist in my account?
  - id: meet.conferenceRecords.smartNotes.get
    intent: Get a smart note from a conference
    question: Can I fetch one smart note from a recorded conference?
  - id: meet.conferenceRecords.smartNotes.list
    intent: List smart notes in a conference
    question: What smart notes were generated for a conference?
  - id: meet.conferenceRecords.transcripts.get
    intent: Get a transcript of a conference
    question: Can I retrieve the full transcript of a recorded conference?
  - id: meet.conferenceRecords.transcripts.list
    intent: List transcripts of a conference
    question: Which transcripts were generated for a conference?
  - id: meet.conferenceRecords.transcripts.entries.get
    intent: Get one transcript entry
    question: Can I fetch a single entry from a conference transcript?
  - id: meet.conferenceRecords.transcripts.entries.list
    intent: List transcript entries
    question: What are the individual entries in a conference transcript?
  phrasing_ops: 14
  slug: google-meet-conferencerecords-api
artifact_total: 19
collections:
- collection_type: open
  name: Google Meet conferenceRecords API
  slug: open-google-meet-conferencerecords-api
- collection_type: open
  name: Google Meet conferenceRecords Google Meet API API
  slug: open-google-meet-google-meet-api-api
- collection_type: open
  name: Google Meet conferenceRecords Spaces API
  slug: open-google-meet-spaces-api
- collection_type: open
  name: Google Meet API
  slug: open-openapi
common:
- group: other
  href: https://artifacts.apis.io/google-meet/capabilities/google-meet-capability-edges.yml
  title: Google Meet Business Capability Map
  type: CapabilityMap
  url: capabilities/google-meet-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/google-meet/rules/google-meet-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-meet-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-meet/rules/google-meet-rules.yml
  title: ''
  type: Spectral
  url: rules/google-meet-rules.yml
- group: design
  href: https://artifacts.apis.io/google-meet/rules/google-meet-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/google-meet-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/google-meet/json-ld/google-meet-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/google-meet-context.jsonld
- group: design
  href: https://artifacts.apis.io/google-meet/vocabulary/google-meet-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/google-meet-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/google-meet/data-model/google-meet-data-model.yml
  title: ''
  type: DataModel
  url: data-model/google-meet-data-model.yml
- group: design
  href: https://artifacts.apis.io/google-meet/conventions/google-meet-conventions.yml
  title: ''
  type: Conventions
  url: conventions/google-meet-conventions.yml
- group: design
  href: https://artifacts.apis.io/google-meet/errors/google-meet-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/google-meet-problem-types.yml
- group: design
  href: https://artifacts.apis.io/google-meet/conformance/google-meet-conformance.yml
  title: ''
  type: Conformance
  url: conformance/google-meet-conformance.yml
- group: other
  href: https://artifacts.apis.io/google-meet/overlays/google-meet-conference-records-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/google-meet-conference-records-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/google-meet/llms/google-meet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/google-meet-llms.txt
- group: auth
  href: https://artifacts.apis.io/google-meet/well-known/google-meet-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/google-meet-security.txt
- group: agent
  href: https://artifacts.apis.io/google-meet/well-known/google-meet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/google-meet-well-known.yml
- group: other
  href: https://artifacts.apis.io/google-meet/hosts/google-meet-hosts.yml
  title: ''
  type: Hosts
  url: hosts/google-meet-hosts.yml
- group: build
  href: https://artifacts.apis.io/google-meet/integrations/google-meet-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/google-meet-integration-edges.yml
- group: build
  href: https://artifacts.apis.io/google-meet/packages/google-meet-packages.yml
  title: ''
  type: SDKs
  url: packages/google-meet-packages.yml
- group: build
  href: https://artifacts.apis.io/google-meet/packages/google-meet-packages.yml
  title: ''
  type: Packages
  url: packages/google-meet-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://accounts.google.com/ServiceLogin?hl=en-US&continue=https://myaccount.google.com/intro/security
- group: start
  title: ''
  type: Sandbox
  url: https://play.google.com/console/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://policies.google.com/privacy?hl=en&fg=1
- group: start
  title: ''
  type: Login
  url: https://accounts.google.com/v3/signin/identifier?continue=https://docs.google.com/&emr=1&followup=https://docs.google.com/&osid=1&passive=1209600&flowName=GlifWebSignIn&flowEntry=ServiceLogin&dsh=S1983413096:1794455806294470
- group: docs
  title: ''
  type: Documentation
  url: https://developers.google.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.googleblog.com/
- group: auth
  href: https://artifacts.apis.io/google-meet/authentication/google-meet-authentication.yml
  title: ''
  type: Authentication
  url: authentication/google-meet-authentication.yml
- group: auth
  href: https://artifacts.apis.io/google-meet/scopes/google-meet-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/google-meet-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/google-meet/plans/google-meet-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/google-meet-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/google-meet/rate-limits/google-meet-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/google-meet-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/google-meet/finops/google-meet-finops.yml
  title: ''
  type: FinOps
  url: finops/google-meet-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.google.com/
- group: agent
  href: https://artifacts.apis.io/google-meet/agentic-access/google-meet-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/google-meet-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/google-meet/security/google-meet-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/google-meet-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/google-meet/security/google-meet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/google-meet-domain-security.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.google.com/workspace/meet/api/guides/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://cloud.google.com/meet/pricing
- group: design
  href: https://artifacts.apis.io/google-meet/json-ld/json-ld.jsonld
  title: ''
  type: JSONLD
  url: json-ld/json-ld.jsonld
- group: company
  title: ''
  type: Blog
  url: https://workspaceupdates.googleblog.com/feeds/posts/default/-/Google%20Meet
created: '2026-03-13'
description: The Google Meet API provides programmatic access to Google Meet video conferencing functionality. It enables applications to create and manage meeting spaces, retrieve conference records including participant details, access recordings and transcripts, and end active conferences. The API supports building integrations that automate meeting workflows and extract meeting data.
finops:
- has_sources: false
  method: generated
  name: Google Meet Finops
  primary_unit: request
  service_category: API
  slug: google-meet-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/google-meet.png
jsonld:
- class_count: 35
  name: Google Meet Context
  property_count: 65
  slug: google-meet-context
- class_count: 4
  name: Json Ld Context
  property_count: 6
  slug: json-ld
layout: provider
modified: '2026-09-16'
name: Google Meet
nav: Providers
network: true
overview: 'Google Meet publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Spaces API and Conference Records API. Tagged areas include Google, Google Workspace, Meetings, Recording, and Transcripts.


  The Google Meet catalog on APIs.io includes 2 JSON-LD contexts and 3 Spectral governance rulesets.


  Google Meet''s developer surface includes sandbox, documentation, authentication, getting-started guide, pricing, engineering blog, and 31 more developer resources.'
plans:
- name: Google Meet Plans Pricing
  plan_count: 1
  slug: google-meet-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 6
  name: Google Meet Rate Limits
  slug: google-meet-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Google Meet — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: google-meet-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Google Meet API Rules
  rule_count: 66
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 5
  slug: google-meet-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: Google Meet API Rules
  rule_count: 17
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 5
  slug: google-meet-spectral-rules
scopes:
- name: Google Meet Scopes
  scope_count: 3
  slug: google-meet-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: strong
  composite: 55.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.59
  coverage:
    artifact_dirs: 32
    catalog_earned: 79.2
    catalog_earned_first_party: 20.0
    catalog_gap: 35.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 76.6
    developer_ergonomics: 58.1
    discoverability: 73.2
    operational_transparency: 38.1
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/google-meet/google-meet-2026-06-20T182215.png
security:
- kind: authentication
  name: Google Meet Authentication
  slug: google-meet-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: Google Meet Domain Security
  slug: google-meet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Google Meet Vulnerability Disclosure
  slug: google-meet-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: google-meet
tags:
- Google
- Google Workspace
- Meetings
- Recording
- Transcripts
- Video Conferencing
website: https://www.google.com/
---
