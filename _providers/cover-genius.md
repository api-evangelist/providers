---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Cover Genius Agentic Access
  operation_count: 8
  slug: cover-genius-agentic-access
  summary_line: 8 operations · 7 acting
api_count: 1
apis:
- description: HTTP POST webhook callbacks notifying partner listener URLs of policy lifecycle events (BOOKING_CREATED, BOOKING_UPDATED, BOOKING_CANCELLED, and renewal events), HMAC-SHA256 signed for verification.
  name: XCover Webhooks and Events
  slug: xcover-webhooks
- baseURL: https://api.xcover.com/x
  baseurl_source: declared
  description: The Bookings API from Cover Genius — 5 operation(s) for bookings.
  name: Cover Genius Bookings API
  slug: cover-genius-bookings-api
- baseURL: https://api.xcover.com/x
  baseurl_source: declared
  description: The Offers API from Cover Genius — 2 operation(s) for offers.
  name: Cover Genius Offers API
  slug: cover-genius-offers-api
artifact_total: 26
asyncapis:
- description: ''
  name: Cover Genius Webhooks
  slug: cover-genius-webhooks
collections:
- collection_type: open
  name: Cover Genius XCover Bookings API
  slug: open-cover-genius-bookings-api
- collection_type: open
  name: Cover Genius XCover Bookings Offers API
  slug: open-cover-genius-offers-api
- collection_type: open
  name: Cover Genius XCover API
  slug: open-cover-genius
common:
- group: design
  href: https://artifacts.apis.io/cover-genius/rules/cover-genius-rules.yml
  title: ''
  type: Spectral
  url: rules/cover-genius-rules.yml
- group: design
  href: https://artifacts.apis.io/cover-genius/json-ld/cover-genius-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cover-genius-context.jsonld
- group: design
  href: https://artifacts.apis.io/cover-genius/vocabulary/cover-genius-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cover-genius-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/cover-genius/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cover-genius/asyncapi/cover-genius-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cover-genius-webhooks.yml
- group: design
  href: https://artifacts.apis.io/cover-genius/data-model/cover-genius-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cover-genius-data-model.yml
- group: design
  href: https://artifacts.apis.io/cover-genius/conventions/cover-genius-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/cover-genius-conventions.yml
- group: design
  href: https://artifacts.apis.io/cover-genius/conventions/cover-genius-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cover-genius-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.covergenius.com/
- group: design
  href: https://artifacts.apis.io/cover-genius/errors/cover-genius-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cover-genius-problem-types.yml
- group: design
  href: https://artifacts.apis.io/cover-genius/conformance/cover-genius-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cover-genius-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cover-genius/llms/cover-genius-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cover-genius-llms.txt
- group: auth
  href: https://artifacts.apis.io/cover-genius/well-known/cover-genius-api-xcover-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cover-genius-api-xcover-com-security.txt
- group: agent
  href: https://artifacts.apis.io/cover-genius/well-known/cover-genius-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cover-genius-well-known.yml
- group: other
  href: https://artifacts.apis.io/cover-genius/hosts/cover-genius-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cover-genius-hosts.yml
- group: build
  href: https://artifacts.apis.io/cover-genius/integrations/cover-genius-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cover-genius-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cover-genius/vendors/cover-genius-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cover-genius-vendors.yml
- group: build
  href: https://artifacts.apis.io/cover-genius/packages/cover-genius-packages.yml
  title: ''
  type: SDKs
  url: packages/cover-genius-packages.yml
- group: build
  href: https://artifacts.apis.io/cover-genius/packages/cover-genius-packages.yml
  title: ''
  type: Packages
  url: packages/cover-genius-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://covergenius.com/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.covergenius.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://covergenius.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://covergenius.com/company/newsroom/
- group: start
  title: ''
  type: GettingStarted
  url: https://partner-docs.covergenius.com/rentalcover/quick-start
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoverGenius
- group: auth
  href: https://artifacts.apis.io/cover-genius/security/cover-genius-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cover-genius-trust-center.yml
- group: other
  href: https://artifacts.apis.io/cover-genius/capabilities/cover-genius-capability-edges.yml
  title: Cover Genius Business Capability Map
  type: X-CapabilityMap
  url: capabilities/cover-genius-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cover-genius/agentic-access/cover-genius-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cover-genius-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cover-genius/security/cover-genius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cover-genius-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cover-genius/authentication/cover-genius-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cover-genius-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cover-genius
- group: company
  title: ''
  type: Website
  url: https://covergenius.com
- group: docs
  title: ''
  type: Documentation
  url: https://partner-docs.covergenius.com
- group: commercial
  href: https://artifacts.apis.io/cover-genius/plans/cover-genius-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cover-genius-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cover-genius/rate-limits/cover-genius-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cover-genius-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cover-genius/finops/cover-genius-finops.yml
  title: ''
  type: FinOps
  url: finops/cover-genius-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://covergenius.com/resources/blog/
coverage:
  checked: '2026-12-22'
  detail: Documentation is provided as markdown on GitBook without a published OpenAPI spec.
  evidence:
  - status: 200
    url: https://partner-docs.covergenius.com/offers/api/reference.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-20'
description: Cover Genius is a global insurtech that provides embedded insurance and protection at the point of sale for leading online brands. Its XCover platform enables partners to create, quote, purchase and manage insurance offers, while XClaim handles claims intake and instant payouts. The company serves e‑commerce, travel and other digital businesses, offering APIs for offers, bookings, webhooks and more, backed by enterprise‑grade security and compliance.
finops:
- has_sources: true
  method: generated
  name: Cover Genius Finops
  primary_unit: ''
  service_category: Insurance and Financial Services
  slug: cover-genius-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cover-genius.png
json_schemas:
- name: Booking
  property_count: 5
  slug: cover-genius-booking
- name: CancelBookingRequest
  property_count: 2
  slug: cover-genius-cancel-booking-request
- name: CancellationResult
  property_count: 4
  slug: cover-genius-cancellation-result
- name: ConfirmOfferRequest
  property_count: 4
  slug: cover-genius-confirm-offer-request
- name: CreateOfferRequest
  property_count: 2
  slug: cover-genius-create-offer-request
- name: ModifyBookingRequest
  property_count: 1
  slug: cover-genius-modify-booking-request
- name: Offer
  property_count: 6
  slug: cover-genius-offer
- name: UpdatePreview
  property_count: 4
  slug: cover-genius-update-preview
jsonld:
- class_count: 11
  name: Cover Genius Context
  property_count: 32
  slug: cover-genius-context
layout: provider
modified: '2026-06-20'
name: Cover Genius
nav: Providers
network: true
overview: 'Cover Genius publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Bookings API, Offers API, and 1 more. Tagged areas include Insurance, Insurtech, Embedded Insurance, Protection, and Claims.


  The Cover Genius catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cover Genius'' developer surface includes getting-started guide, authentication, documentation, engineering blog, and 33 more developer resources.'
plans:
- name: Cover Genius Plans Pricing
  plan_count: 1
  slug: cover-genius-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 3
  name: Cover Genius Rate Limits
  slug: cover-genius-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Cover Genius API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: cover-genius-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.56
      facet: regulatory
      mean: 16.6
      score: 27.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.91
  coverage:
    artifact_dirs: 33
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 24.0
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 72.5
    developer_ergonomics: 51.7
    discoverability: 85.7
    operational_transparency: 42.9
  previous_composite: 28.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 27.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cover-genius/cover-genius-2026-06-20T175139.png
security:
- kind: authentication
  name: Cover Genius Authentication
  slug: cover-genius-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cover Genius Domain Security
  slug: cover-genius-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Cover Genius Trust Center
  slug: cover-genius-trust-center
  summary_line: SOC 2, PCI DSS
skill_count: 2
skills:
- name: cover-genius-modify-booking
  slug: cover-genius-modify-booking
  url: https://artifacts.apis.io/cover-genius/skills/cover-genius-modify-booking.md
- name: cover-genius-offer-management
  slug: cover-genius-offer-management
  url: https://artifacts.apis.io/cover-genius/skills/cover-genius-offer-management.md
slug: cover-genius
tags:
- Insurance
- Insurtech
- Embedded Insurance
- Protection
- Claims
website: https://covergenius.com
---
