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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Gondola Agentic Access
  operation_count: 2
  slug: gondola-ai-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.gondola.ai
  baseurl_source: declared
  description: The infrastructure API from Gondola — 1 operation(s) for infrastructure.
  name: Gondola Infrastructure API
  slug: gondola-ai-infrastructure-api
- baseURL: https://api.gondola.ai
  baseurl_source: declared
  description: The partner-search API from Gondola — 1 operation(s) for partner-search.
  name: Gondola Partner Search API
  slug: gondola-ai-partner-search-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/gondola-ai/capabilities/gondola-ai-capability-edges.yml
  title: Gondola Business Capability Map
  type: CapabilityMap
  url: capabilities/gondola-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/gondola-ai/agentic-access/gondola-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gondola-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gondola-ai/rules/gondola-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/gondola-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/gondola-ai/json-ld/gondola-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gondola-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/gondola-ai/vocabulary/gondola-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gondola-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gondola-ai/data-model/gondola-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gondola-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gondola-ai/security/gondola-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/gondola-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/gondola-ai/errors/gondola-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gondola-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gondola-ai/conformance/gondola-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gondola-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gondola-ai/llms/gondola-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gondola-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/gondola-ai/well-known/gondola-ai-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gondola-ai-support-security.txt
- group: auth
  href: https://artifacts.apis.io/gondola-ai/well-known/gondola-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gondola-ai-security.txt
- group: auth
  href: https://artifacts.apis.io/gondola-ai/well-known/gondola-ai-gondola-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gondola-ai-gondola-security.txt
- group: agent
  href: https://artifacts.apis.io/gondola-ai/well-known/gondola-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gondola-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/gondola-ai/hosts/gondola-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gondola-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/gondola-ai/vendors/gondola-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gondola-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gondola.ai/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.gondola.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gondola.ai/privacy
- group: company
  title: ''
  type: Blog
  url: https://blog.gondola.ai/
- group: auth
  href: https://artifacts.apis.io/gondola-ai/authentication/gondola-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gondola-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/gondola-ai/security/gondola-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gondola-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gondola-ai/security/gondola-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gondola-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gondola.ai/
created: '2026-11-10'
description: Gondola is a free hotel booking tool built for frequent travelers. It lets users earn hotel points, credit card points, status nights, and 3‑7% cash back on every stay, booking directly with major hotel chains and independents. Founded in 2022, Gondola aims to help travelers maximize rewards and simplify hotel reservations.
image: https://www.gondola.ai/assets/meta-bg.png
json_schemas:
- name: HealthResponse
  property_count: 1
  slug: gondola-ai-health-response
- name: PartnerSearchRequest
  property_count: 6
  slug: gondola-ai-partner-search-request
- name: PartnerSearchResponse
  property_count: 3
  slug: gondola-ai-partner-search-response
jsonld:
- class_count: 38
  name: Gondola Ai Context
  property_count: 166
  slug: gondola-ai-context
layout: provider
modified: '2026-11-10'
name: Gondola
nav: Providers
network: true
overview: 'Gondola publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Infrastructure API and Partner Search API. Tagged areas include Travel, Rewards, Hotel Booking, Fintech, and Consumer.


  The Gondola catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gondola''s developer surface includes support, engineering blog, authentication, and 21 more developer resources.'
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Gondola API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: gondola-ai-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    base: 34.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.38
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 62.8
    developer_ergonomics: 17.4
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gondola-ai/gondola-ai-2026-12-08T212842.png
security:
- kind: authentication
  name: Gondola Authentication
  slug: gondola-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Gondola Domain Security
  slug: gondola-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Gondola Vulnerability Disclosure
  slug: gondola-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: gondola-ai
tags:
- Travel
- Rewards
- Hotel Booking
- Fintech
- Consumer
website: https://gondola.ai/
---
