---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
    idempotency: documented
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
  score: 36.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: UVeye Agentic Access
  operation_count: 8
  slug: uveye-agentic-access
  summary_line: 8 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.uveye.dev/v1
  baseurl_source: declared
  description: Appraisal / quote data derived from an inspection.
  name: UVeye Appraisal API
  phrasing_intents:
  - id: getQuoteByInspection
    intent: Get an appraisal quote for an inspection
    question: What is the offer price and reconditioning cost for a vehicle inspection?
  phrasing_ops: 1
  slug: uveye-appraisal-api
- baseURL: https://api.uveye.dev/v1
  baseurl_source: declared
  description: Retrieve vehicle inspection data and the most recent inspections for a site or site group.
  name: UVeye Inspections API
  phrasing_intents:
  - id: getInspectionDetails
    intent: Get a vehicle inspection record
    question: How do I pull the full inspection record for a vehicle by VIN?
  - id: listLatestInspections
    intent: List recent inspections at a site
    question: What were the most recent inspections at a GM dealer site?
  phrasing_ops: 2
  slug: uveye-inspections-api
- baseURL: https://api.uveye.dev/v1
  baseurl_source: declared
  description: Inspection imagery.
  name: UVeye Media API
  phrasing_intents:
  - id: getInspectionImage
    intent: Get an inspection image by key
    question: How do I download an inspection image using its key?
  phrasing_ops: 1
  slug: uveye-media-api
- baseURL: https://api.uveye.dev/v1
  baseurl_source: declared
  description: Submit dealer inventory for merchandising and mark vehicles sold.
  name: UVeye Merchandise API
  phrasing_intents:
  - id: submitMerchandiseInventory
    intent: Submit vehicle inventory for merchandising
    question: How do I push VINs and vehicle data so UVeye can scan and render them?
  - id: markMerchandiseVehiclesSold
    intent: Mark vehicles sold
    question: How do I stop UVeye from merchandising a vehicle after it sells?
  phrasing_ops: 2
  slug: uveye-merchandise-api
- baseURL: https://api.uveye.dev/v1
  baseurl_source: declared
  description: Generate and record customer-facing public inspection links.
  name: UVeye Public Links API
  phrasing_intents:
  - id: createInspectionPublicLink
    intent: Create a shareable link to an inspection
    question: How do I give a customer a link to view an inspection?
  - id: recordInspectionShared
    intent: Record that an inspection was shared
    question: How do I log that I sent a customer an inspection link?
  phrasing_ops: 2
  slug: uveye-public-links-api
artifact_total: 21
asyncapis:
- description: ''
  name: Uveye Merchandise Webhooks
  slug: uveye-merchandise-webhooks
collections:
- collection_type: open
  name: UVeye Public API v1 Appraisal API
  slug: open-uveye-appraisal-api
- collection_type: open
  name: UVeye Public API v1 Inspections API
  slug: open-uveye-inspections-api
- collection_type: open
  name: UVeye Public API v1 Media API
  slug: open-uveye-media-api
- collection_type: open
  name: UVeye Public API v1 Merchandise API
  slug: open-uveye-merchandise-api
- collection_type: open
  name: UVeye Public API v1 Public Links API
  slug: open-uveye-public-links-api
common:
- group: agent
  href: https://artifacts.apis.io/uveye/mcp/uveye-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/uveye-mcp.yml
- group: other
  href: https://artifacts.apis.io/uveye/overlays/uveye-public-api-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uveye-public-api-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/uveye/agentic-access/uveye-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/uveye-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/uveye/security/uveye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uveye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uveye.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.v1.uveye.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://api.v1.uveye.dev/
- group: docs
  title: ''
  type: APIReference
  url: https://api.v1.uveye.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.v1.uveye.dev/
- group: build
  title: ''
  type: Postman
  url: https://api.v1.uveye.dev/
- group: operate
  title: ''
  type: Support
  url: https://uveye.com/customer-support/
- group: company
  title: ''
  type: Blog
  url: https://uveye.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://uveye.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UVeye
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uveye.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uveye.com/terms-and-conditions/
- group: start
  title: ''
  type: SignUp
  url: https://us.backoffice.uveye.app/
- group: auth
  href: https://artifacts.apis.io/uveye/security/uveye-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/uveye-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.uveye.com/
- group: auth
  title: ''
  type: Security
  url: https://trust.uveye.com/
- group: build
  title: ''
  type: Integrations
  url: https://uveye.com/partners/integrations/
- group: company
  title: ''
  type: Careers
  url: https://uveye.com/careers/
- group: design
  href: https://artifacts.apis.io/uveye/asyncapi/uveye-merchandise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/uveye-merchandise-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/uveye/authentication/uveye-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uveye-authentication.yml
- group: design
  href: https://artifacts.apis.io/uveye/conventions/uveye-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uveye-conventions.yml
- group: design
  href: https://artifacts.apis.io/uveye/conventions/uveye-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uveye-conventions.yml
- group: design
  href: https://artifacts.apis.io/uveye/conformance/uveye-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uveye-conformance.yml
- group: operate
  href: https://artifacts.apis.io/uveye/changelog/uveye-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/uveye-changelog.yml
- group: design
  href: https://artifacts.apis.io/uveye/lifecycle/uveye-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uveye-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/uveye/rate-limits/uveye-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/uveye-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/uveye/sandbox/uveye-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/uveye-sandbox.yml
- group: build
  href: https://artifacts.apis.io/uveye/packages/uveye-packages.yml
  title: ''
  type: Packages
  url: packages/uveye-packages.yml
- group: agent
  href: https://artifacts.apis.io/uveye/well-known/uveye-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uveye-well-known.yml
- group: agent
  href: https://artifacts.apis.io/uveye/llms/uveye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uveye-llms.txt
- group: agent
  href: https://artifacts.apis.io/uveye/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/uveye/security/uveye-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uveye-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/uveye/privacy/uveye-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uveye-privacy-policy.yml
created: '2026-08-02'
description: 'UVeye builds AI-powered automated vehicle inspection systems — "the MRI for cars" — that drive a vehicle through a scanning lane and produce a full condition report in seconds. Four scanning modules cover the vehicle: Artemis (tires and tread), Helios (undercarriage), Atlas (exterior body damage) and Apollo (interior). The systems are deployed across dealership service lanes, fleet and leasing depots, auctions and remarketing lots, rental returns, OEM manufacturing and logistics/PDI ports. UVeye exposes the resulting inspection data to third parties through the UVeye Public API v1 — inspection detail lookups by VIN, license plate, inspection id or barcode, latest-inspection discovery by site or site group, customer-facing public inspection links, appraisal/quote data, inspection imagery, and a Merchandise surface that ingests dealer inventory and pushes rendered multi-angle imagery back over a signed webhook. Headquartered in Teaneck, New Jersey with offices in Norcross GA,
  Tel Aviv and London.'
image: https://uveye.com/favicon.ico
layout: provider
modified: '2026-08-02'
name: UVeye
nav: Providers
network: true
overview: 'UVeye publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Appraisal API, Inspections API, Media API, and 2 more. Tagged areas include Automotive, Vehicle Inspection, Artificial Intelligence, Computer Vision, and Dealership.


  The UVeye catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  UVeye''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 30 more developer resources.'
random_paper: 38
rate_limits:
- limit_count: 3
  name: UVeye Rate Limits
  slug: uveye-rate-limits
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: UVeye API Rules
  rule_count: 69
  severity_counts:
    error: 65
    hint: 0
    info: 3
    warn: 1
  slug: uveye-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.83
  coverage:
    artifact_dirs: 32
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 31.8
    contract_quality: 62.8
    developer_ergonomics: 69.2
    discoverability: 73.2
    operational_transparency: 64.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/uveye/uveye-2026-08-17T082702.png
security:
- kind: authentication
  name: UVeye Authentication
  slug: uveye-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: UVeye Domain Security
  slug: uveye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UVeye Vulnerability Disclosure
  slug: uveye-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: UVeye Trust Center
  slug: uveye-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: Pull appraisal and reconditioning cost from a UVeye inspection
  slug: uveye-appraise-and-recondition
  url: https://artifacts.apis.io/uveye/skills/uveye-appraise-and-recondition.md
- name: Share a UVeye inspection with a customer
  slug: uveye-share-inspection-with-customer
  url: https://artifacts.apis.io/uveye/skills/uveye-share-inspection-with-customer.md
- name: Sync dealer inventory to UVeye Merchandise
  slug: uveye-sync-merchandise-inventory
  url: https://artifacts.apis.io/uveye/skills/uveye-sync-merchandise-inventory.md
slug: uveye
tags:
- Automotive
- Vehicle Inspection
- Artificial Intelligence
- Computer Vision
- Dealership
- Fleet Management
- Auctions and Remarketing
- Automotive Retail
- Inspection Data
- Company
website: https://uveye.com/
---
