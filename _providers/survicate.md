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
  band_gated_from: agent-native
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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 50.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Survicate Agentic Access
  operation_count: 9
  slug: survicate-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 1
apis:
- description: The Survicate JavaScript SDK enables web-based feedback collection on websites and web applications. It provides methods to trigger surveys, set visitor traits, handle custom events, and control surve
  name: Survicate JavaScript SDK
  slug: survicate-javascript-sdk
- description: Survicate Mobile SDKs for iOS, Android, React Native, Flutter, and Unity enable in-app survey collection on mobile platforms with integrations for Segment, UXCam, and FullStory.
  name: Survicate Mobile SDK
  slug: survicate-mobile-sdk
- description: Survicate Webhooks enable real-time event-driven integrations by subscribing to events triggered by Survicate surveys such as new responses and survey completions.
  name: Survicate Webhooks
  slug: survicate-webhooks
- baseURL: https://data.survicate.com
  baseurl_source: declared
  description: GDPR personal data management operations
  name: Survicate Personal Data API
  slug: survicate-personal-data-api
- baseURL: https://data.survicate.com
  baseurl_source: declared
  description: Operations related to survey respondents
  name: Survicate Respondents API
  slug: survicate-respondents-api
- baseURL: https://data.survicate.com
  baseurl_source: declared
  description: Operations related to survey responses
  name: Survicate Responses API
  slug: survicate-responses-api
- baseURL: https://data.survicate.com
  baseurl_source: declared
  description: Operations related to surveys and their questions
  name: Survicate Surveys API
  slug: survicate-surveys-api
artifact_total: 26
collections:
- collection_type: open
  name: Survicate Data Export Personal Data API
  slug: open-survicate-personal-data-api
- collection_type: open
  name: Survicate Data Export Personal Data Respondents API
  slug: open-survicate-respondents-api
- collection_type: open
  name: Survicate Data Export Personal Data Responses API
  slug: open-survicate-responses-api
- collection_type: open
  name: Survicate Data Export Personal Data Surveys API
  slug: open-survicate-surveys-api
common:
- group: other
  href: https://artifacts.apis.io/survicate/capabilities/survicate-capability-edges.yml
  title: Survicate Business Capability Map
  type: CapabilityMap
  url: capabilities/survicate-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/survicate/agentic-access/survicate-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/survicate-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/survicate/security/survicate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/survicate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/survicate/security/survicate-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/survicate-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/survicate/security/survicate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/survicate-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/survicate/authentication/survicate-authentication.yml
  title: ''
  type: Authentication
  url: authentication/survicate-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://survicate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.survicate.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/Survicate
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/products/survicate/
- group: company
  title: ''
  type: Blog
  url: https://survicate.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://survicate.com/pricing/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.survicate.com/
- group: other
  title: ''
  type: X
  url: https://x.com/Survicate
- group: commercial
  href: https://artifacts.apis.io/survicate/plans/survicate-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/survicate-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/survicate/rate-limits/survicate-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/survicate-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/survicate/finops/survicate-finops.yml
  title: ''
  type: FinOps
  url: finops/survicate-finops.yml
- group: design
  href: https://artifacts.apis.io/survicate/vocabulary/survicate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/survicate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/survicate/json-ld/survicate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/survicate-context.jsonld
- group: other
  href: https://artifacts.apis.io/survicate/compliance/survicate-compliance.yml
  title: ''
  type: Attestations
  url: compliance/survicate-compliance.yml
created: '2026-06-13'
description: Survicate is a customer feedback and survey platform with a REST API for managing surveys, collecting responses, segmenting audiences, and integrating feedback into CRM and analytics tools. The platform provides a Data Export API (v2) for retrieving survey data, a JavaScript SDK for web-based feedback collection, Mobile SDKs for iOS, Android, React Native, Flutter, and Unity, and Webhooks for event-driven integrations.
examples:
- key_count: 5
  name: List Surveys Example
  slug: list-surveys-example
- key_count: 5
  name: Survey Response Example
  slug: survey-response-example
finops:
- has_sources: false
  method: generated
  name: Survicate Finops
  primary_unit: ''
  service_category: ''
  slug: survicate-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/survicate.png
json_schemas:
- name: Survicate Survey Response
  property_count: 5
  slug: survicate-response
- name: Survicate Survey
  property_count: 7
  slug: survicate-survey
jsonld:
- class_count: 27
  name: Survicate Context
  property_count: 5
  slug: survicate-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.survicate.com over HTTP.
  name: Survicate MCP Server
  slug: survicate
modified: '2026-06-13'
name: Survicate
nav: Providers
network: true
overview: 'Survicate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Personal Data API, Respondents API, Responses API, and 4 more. Tagged areas include Surveys, Customer Feedback, NPS, User Research, and Feedback Analytics.


  The Survicate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Survicate''s developer surface includes authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
plans:
- name: Survicate Plans Pricing
  plan_count: 4
  slug: survicate-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 2
  name: Survicate Rate Limits
  slug: survicate-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Survicate — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: survicate-jsonschema-spectral-rules
score:
  band: developing
  composite: 40.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 38.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.65
  coverage:
    artifact_dirs: 23
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 23.5
    contract_quality: 59.1
    developer_ergonomics: 23.3
    discoverability: 66.7
    operational_transparency: 33.3
  previous_composite: 40.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/survicate/survicate-2026-06-20T194742.png
security:
- kind: authentication
  name: Survicate Authentication
  slug: survicate-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Survicate Domain Security
  slug: survicate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Survicate Vulnerability Disclosure
  slug: survicate-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Survicate Trust Center
  slug: survicate-trust-center
  summary_line: ISO 27001, PCI DSS, HIPAA, GDPR
slug: survicate
tags:
- Surveys
- Customer Feedback
- NPS
- User Research
- Feedback Analytics
- CRM Integration
- Customer Experience
website: https://survicate.com/
---
