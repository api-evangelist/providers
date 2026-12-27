---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The RainFocus RESTful integration API. Requests are dispatched against api.rainfocus.com and are keyed on an apiProfile identifier - a named API Profile configured per customer in the RainFocus Integr
  name: RainFocus Platform API
  slug: rainfocus-platform-api
- description: RainFocus Nexus MCP Profiles, announced 7 July 2026, is a first-party remote Model Context Protocol server that exposes live RainFocus event data to AI clients. The endpoint answers at https://api.rai
  name: RainFocus Nexus MCP Profiles
  slug: rainfocus-mcp
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/rainfocus/rate-limits/rainfocus-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rainfocus-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://www.rainfocus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://learn.rainfocus.com/secure-integrations
- group: operate
  title: ''
  type: Support
  url: https://help.rainfocus.com/s/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.rainfocus.com/s/
- group: company
  title: ''
  type: Blog
  url: https://www.rainfocus.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.rainfocus.com/feed/
- group: start
  title: ''
  type: SignUp
  url: https://www.rainfocus.com/request-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rainfocus.com/privacy-security/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rainfocus.com/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.rainfocus.com/privacy-security/vulnerability-disclosure/
- group: auth
  href: https://artifacts.apis.io/rainfocus/security/rainfocus-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rainfocus-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.rainfocus.com/privacy-security/
- group: auth
  href: https://artifacts.apis.io/rainfocus/conformance/rainfocus-conformance.yml
  title: ''
  type: Compliance
  url: conformance/rainfocus-conformance.yml
- group: design
  href: https://artifacts.apis.io/rainfocus/conformance/rainfocus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rainfocus-conformance.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.rainfocus.com/
- group: design
  href: https://artifacts.apis.io/rainfocus/lifecycle/rainfocus-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rainfocus-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/rainfocus/well-known/rainfocus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rainfocus-well-known.yml
- group: agent
  href: https://artifacts.apis.io/rainfocus/llms/rainfocus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rainfocus-llms.txt
- group: build
  href: https://artifacts.apis.io/rainfocus/packages/rainfocus-packages.yml
  title: ''
  type: Packages
  url: packages/rainfocus-packages.yml
- group: commercial
  href: https://artifacts.apis.io/rainfocus/plans/rainfocus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rainfocus-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/rainfocus/security/rainfocus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rainfocus-domain-security.yml
- group: commercial
  title: ''
  type: APITerms
  url: https://www.rainfocus.com/privacy-security/api-terms-and-conditions/
- group: commercial
  href: https://artifacts.apis.io/rainfocus/terms/rainfocus-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rainfocus-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rainfocus/privacy/rainfocus-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rainfocus-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rainfocus/compliance/rainfocus-compliance.yml
  title: ''
  type: Attestations
  url: compliance/rainfocus-compliance.yml
- group: other
  href: https://artifacts.apis.io/rainfocus/eligibility/rainfocus-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rainfocus-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rainfocus/ai-preferences/rainfocus-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rainfocus-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rainfocus/data-license/rainfocus-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rainfocus-data-license.yml
created: '2026-08-26'
description: 'RainFocus is a Lehi, Utah based enterprise event management and event marketing platform used by large B2B organizations to run conferences, roadshows, field-marketing programs, kickoffs and webinars from a single data-first system. The platform spans registration, call for papers, speaker enablement, sponsor and exhibitor activation, meetings management, on-site check-in and badge printing, a mobile app, and portfolio-level analytics, all anchored on a Global Attendee Profile. Its developer surface is delivered as a customer-provisioned "Integration Suite": RESTful APIs at api.rainfocus.com governed by named API Profiles with modular field mappings and OAuth (Global) client credentials, plus RainFocus Nexus MCP Profiles - an OAuth-secured remote Model Context Protocol server at api.rainfocus.com/mcp/ that lets AI agents read live session capacity, check-in status, attendee, exhibitor and session records and write back changes such as closing registration or updating speaker
  details, with per-event scoping and audit logging. No OpenAPI, GraphQL, AsyncAPI, WSDL or Protobuf contract is published to the public web; API and MCP reference material lives behind the RainFocus Help Center and the customer statement of work.'
image: https://www.rainfocus.com/assets/images/default-open-graph.jpg
layout: provider
mcp_servers:
- description: RainFocus Nexus MCP Profiles is a first-party, hosted, remote Model Context Protocol server for live event data. It was announced on 7 July 2026 and RainFocus describes it as "the first native MCP wit
  name: RainFocus MCP Server
  slug: rainfocus-nexus-mcp
modified: '2026-08-26'
name: RainFocus
nav: Providers
network: true
overview: 'RainFocus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Event, Event Management, Event Marketing, and Registration.


  RainFocus'' developer surface includes documentation, support, engineering blog, signup flow, and 25 more developer resources.'
plans:
- name: RainFocus Plans Pricing
  plan_count: 0
  slug: rainfocus-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: RainFocus Rate Limits
  slug: rainfocus-rate-limits
scopes:
- name: RainFocus Scopes
  scope_count: 1
  slug: rainfocus-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 34.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    base: 29.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.23
  coverage:
    artifact_dirs: 24
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 23.8
  previous_composite: 34.2
  provenance:
    conformance: first-party
    mcp: first-party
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
screenshot: https://apis.io/screenshots/rainfocus/rainfocus-2026-09-02T152828.png
security:
- kind: authentication
  name: RainFocus Authentication
  slug: rainfocus-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: RainFocus Domain Security
  slug: rainfocus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: RainFocus Vulnerability Disclosure
  slug: rainfocus-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: RainFocus Trust Center
  slug: rainfocus-trust-center
  summary_line: SOC 2 (AICPA SOC), ISO/IEC 27001:2022, PCI DSS
slug: rainfocus
tags:
- Company
- Event
- Event Management
- Event Marketing
- Registration
- Conferences
- Webinars
- Marketing Technology
- Attendee Data
- MCP
- Agents
- Enterprise Software
- Software-as-a-Service
website: https://www.rainfocus.com/
---
