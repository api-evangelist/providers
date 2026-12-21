---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-20'
api_count: 1
apis:
- description: Lance provides AI agent services for hotels but does not publish a public developer API or documentation.
  name: Lance API
  slug: lance-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/lance/conformance/lance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lance-conformance.yml
- group: other
  href: https://artifacts.apis.io/lance/hosts/lance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lance-hosts.yml
- group: build
  href: https://artifacts.apis.io/lance/integrations/lance-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lance-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lance/vendors/lance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lance-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lance.live/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.lance.live/news
- group: other
  title: ''
  type: Leadership
  url: https://www.lance.live/product/management
- group: start
  title: ''
  type: GettingStarted
  url: https://www.lance.live/get-started
- group: docs
  title: ''
  type: Documentation
  url: https://www.lance.live/guides/ai-voice-agent-for-hotels
- group: auth
  href: https://artifacts.apis.io/lance/security/lance-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lance-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lance/security/lance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lance-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://www.lance.live/news
- group: auth
  href: https://artifacts.apis.io/lance/security/lance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lance-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lance/llms/lance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lance-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.lance.live
- group: start
  title: ''
  type: Login
  url: https://www.lance.live/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lance.live/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lance.live/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/lance/terms/lance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lance/privacy/lance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lance/eligibility/lance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lance-eligibility.yml
coverage:
  checked: '2026-12-10'
  detail: Lance does not publish any public developer API, OpenAPI spec, or documentation.
  evidence:
  - status: 200
    url: https://www.lance.live
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: 'Lance (Lance AI, Inc.) is a Y Combinator Winter 2026 company building autonomous AI agents for hotel operations. Its platform handles guest interactions and back-of-house coordination end to end: a Receptionist agent answers guest calls, SMS, email, and hotel messaging platforms 24/7 in multiple languages, resolving questions and routing service requests; a Sales agent responds to booking inquiries and RFPs, qualifies leads, and follows up on opportunities; and Lance Pad is a tablet-based coordination surface that replaces walkie-talkies and tracks guest requests, housekeeping, work orders, and scheduling in real time. Lance reports use across brands including Marriott, Hilton, and Hyatt and more than 50 hotels, citing an 89% call success rate and a 30%+ reduction in front-desk call volume. Architecturally the company is notable for deliberately avoiding integration APIs: it uses computer-use and computer-vision agents to drive legacy property management, task, and reservation
  systems through their user interfaces rather than through vendor APIs. Lance is surfaced here as a portfolio company of Y Combinator. It publishes no public developer API, OpenAPI definition, SDKs, developer portal, or documentation surface.'
image: https://www.lance.live/og-image.png
layout: provider
modified: '2026-10-06'
name: Lance
nav: Providers
network: true
overview: 'Lance is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Hospitality, and Hotels.


  Lance''s developer surface includes getting-started guide, documentation, engineering blog, and 18 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 25.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.67
      facet: regulatory
      mean: 17.9
      score: 29.0
      weight: 0.15
    base: 23.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 25.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 29.0
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lance/lance-2026-07-25T224604.png
security:
- kind: domain-security
  name: Lance Domain Security
  slug: lance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lance Vulnerability Disclosure
  slug: lance-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Lance Trust Center
  slug: lance-trust-center
  summary_line: trust center published
slug: lance
tags:
- Company
- Artificial Intelligence
- AI Agents
- Hospitality
- Hotels
- Hotel Operations
- Voice AI
- Customer Service
- Computer Use Agents
- Software-as-a-Service
website: https://www.lance.live
---
