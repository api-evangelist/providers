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
    error_semantics: verified
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Swyfft Agentic Access
  operation_count: 5
  slug: swyfft-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 2
apis:
- baseURL: https://beta.swyfft.com
  baseurl_source: declared
  description: The Address API from Swyfft, for address.
  name: Swyfft Address API
  slug: swyfft-address-api
- baseURL: https://beta.swyfft.com
  baseurl_source: declared
  description: The Addresses API from Swyfft, for addresses.
  name: Swyfft Addresses API
  slug: swyfft-addresses-api
- baseURL: https://beta.swyfft.com
  baseurl_source: declared
  description: The Partnerapi API from Swyfft, for partnerapi.
  name: Swyfft Partnerapi API
  slug: swyfft-partnerapi-api
- baseURL: https://www.swyfft.com
  baseurl_source: declared
  description: The PartnerApiV2Capabilities API from Swyfft, for partnerapiv2capabilities.
  name: Swyfft Partner API V2Capabilities API
  slug: swyfft-partnerapiv2capabilities-api
- baseURL: https://www.swyfft.com
  baseurl_source: declared
  description: The PartnerApiV2QuoteGroups API from Swyfft, for partnerapiv2quotegroups.
  name: Swyfft Partner API V2Quote Groups API
  slug: swyfft-partnerapiv2quotegroups-api
- baseURL: https://www.swyfft.com
  baseurl_source: declared
  description: The PartnerApiV2Status API from Swyfft, for partnerapiv2status.
  name: Swyfft Partner API V2Status API
  slug: swyfft-partnerapiv2status-api
- baseURL: https://beta.swyfft.com
  baseurl_source: declared
  description: The Quote API from Swyfft, for quote.
  name: Swyfft Quote API
  slug: swyfft-quote-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/swyfft/agentic-access/swyfft-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/swyfft-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/swyfft/rate-limits/swyfft-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/swyfft-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/swyfft/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/swyfft/conventions/swyfft-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/swyfft-conventions.yml
- group: design
  href: https://artifacts.apis.io/swyfft/conventions/swyfft-conventions.yml
  title: ''
  type: Conventions
  url: conventions/swyfft-conventions.yml
- group: start
  href: https://artifacts.apis.io/swyfft/sandbox/swyfft-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/swyfft-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/swyfft/lifecycle/swyfft-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/swyfft-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swyfft/lifecycle/swyfft-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/swyfft-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/swyfft/errors/swyfft-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/swyfft-error-codes.yml
- group: design
  href: https://artifacts.apis.io/swyfft/errors/swyfft-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/swyfft-problem-types.yml
- group: other
  href: https://artifacts.apis.io/swyfft/overlays/swyfft-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/swyfft-openapi-generated-overlay.yaml
- group: build
  href: https://artifacts.apis.io/swyfft/integrations/swyfft-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/swyfft-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/swyfft/authentication/swyfft-authentication.yml
  title: ''
  type: Authentication
  url: authentication/swyfft-authentication.yml
- group: design
  href: https://artifacts.apis.io/swyfft/rules/swyfft-rules.yml
  title: ''
  type: Spectral
  url: rules/swyfft-rules.yml
- group: design
  href: https://artifacts.apis.io/swyfft/json-ld/swyfft-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/swyfft-context.jsonld
- group: design
  href: https://artifacts.apis.io/swyfft/vocabulary/swyfft-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/swyfft-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/swyfft/data-model/swyfft-data-model.yml
  title: ''
  type: DataModel
  url: data-model/swyfft-data-model.yml
- group: design
  href: https://artifacts.apis.io/swyfft/conformance/swyfft-conformance.yml
  title: ''
  type: Conformance
  url: conformance/swyfft-conformance.yml
- group: other
  href: https://artifacts.apis.io/swyfft/hosts/swyfft-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/swyfft-hosts.yml
- group: other
  href: https://artifacts.apis.io/swyfft/vendors/swyfft-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/swyfft-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.swyfft.com/
- group: auth
  href: https://artifacts.apis.io/swyfft/security/swyfft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/swyfft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://swyfft.com
- group: docs
  title: ''
  type: Documentation
  url: https://api.swyfft.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api.swyfft.com/
- group: operate
  title: ''
  type: Support
  url: https://swyfft.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://swyfft.com/faq
- group: company
  title: ''
  type: About
  url: https://swyfft.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://swyfft.com/privacy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://swyfft.com/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/swyfft/
created: '2026-12-18'
description: Swyfft (Swyfft LLC) provides a modern homeowners insurance platform that leverages big data and analytics to simplify the process of obtaining coverage. By allowing users to enter their address, the service quickly generates personalized insurance quotes, streamlining the traditionally complex experience. Swyfft also publishes a Partner API for agents and partners, with key-authenticated Quote and Address resources, a sandbox at demo.swyfft.com and a live endpoint at www.swyfft.com/partnerapi/v1.
image: https://www.swyfft.com/images/singleSShieldSwyfft-144x144.png
json_schemas:
- name: GetAddressResponse
  property_count: 3
  slug: swyfft-get-address-response
- name: GetAddressesResponse
  property_count: 3
  slug: swyfft-get-addresses-response
- name: PostPartnerapiV2QuoteGroupsResponse
  property_count: 2
  slug: swyfft-post-partnerapi-v2-quote-groups-response
- name: PutPartnerapiV1Response
  property_count: 3
  slug: swyfft-put-partnerapi-v1-response
- name: PutQuoteRequest
  property_count: 2
  slug: swyfft-put-quote-request
- name: PutQuoteResponse
  property_count: 3
  slug: swyfft-put-quote-response
- name: Swyfft.Services.PartnerApi.Model.V2.PartnerV2Capabilities
  property_count: 3
  slug: swyfft-swyfft-services-partner-api-model-v2-partner-v2-capabilities
- name: Swyfft.Services.PartnerApi.Model.V2.PartnerV2PatchRequest
  property_count: 1
  slug: swyfft-swyfft-services-partner-api-model-v2-partner-v2-patch-request
- name: Swyfft.Services.PartnerApi.Model.V2.PartnerV2QuoteGroup
  property_count: 4
  slug: swyfft-swyfft-services-partner-api-model-v2-partner-v2-quote-group
- name: Swyfft.Services.PartnerApi.Model.V2.PartnerV2RateRequest
  property_count: 10
  slug: swyfft-swyfft-services-partner-api-model-v2-partner-v2-rate-request
jsonld:
- class_count: 9
  name: Swyfft Context
  property_count: 9
  slug: swyfft-context
layout: provider
modified: '2026-12-24'
name: Swyfft
nav: Providers
network: true
overview: 'Swyfft publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Address API, Addresses API, Partnerapi API, and 4 more. Tagged areas include Insurance, Homeowners, Big Data, Analytics, and Platform.


  The Swyfft catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Swyfft''s developer surface includes sandbox, authentication, engineering blog, documentation, API reference, support, and 25 more developer resources.'
plans:
- name: Swyfft Plans Pricing
  plan_count: 0
  slug: swyfft-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 2
  name: Swyfft Rate Limits
  slug: swyfft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Swyfft API Rules
  rule_count: 55
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 2
  slug: swyfft-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.1
  coverage:
    artifact_dirs: 26
    catalog_earned: 67.8
    catalog_earned_first_party: 8.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 38.8
    developer_ergonomics: 43.6
    discoverability: 66.1
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 5
      marker_coverage: 62.5
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Swyfft Authentication
  slug: swyfft-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Swyfft Domain Security
  slug: swyfft-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: quote-homeowners-policy
  slug: swyfft-quote-homeowners-policy
  url: https://artifacts.apis.io/swyfft/skills/swyfft-quote-homeowners-policy.md
slug: swyfft
tags:
- Insurance
- Homeowners
- Big Data
- Analytics
- Platform
- Company
- Insurtech
- Quotes
website: https://swyfft.com
---
