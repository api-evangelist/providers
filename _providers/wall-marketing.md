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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 53.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Wall Marketing Agentic Access
  operation_count: 20
  slug: wall-marketing-agentic-access
  summary_line: 20 operations · 9 acting
api_count: 1
apis:
- baseURL: https://www.wall.marketing/api/v1
  baseurl_source: declared
  description: The Account API from Wall Marketing, for account.
  name: Wall Marketing Account API
  slug: wall-marketing-account-api
- baseURL: https://www.wall.marketing/api/v1
  baseurl_source: declared
  description: The Bookings API from Wall Marketing, for bookings.
  name: Wall Marketing Bookings API
  slug: wall-marketing-bookings-api
- baseURL: https://www.wall.marketing/api/v1
  baseurl_source: declared
  description: The Creatives API from Wall Marketing, for creatives.
  name: Wall Marketing Creatives API
  slug: wall-marketing-creatives-api
- baseURL: https://www.wall.marketing/api/v1
  baseurl_source: declared
  description: The Quotes API from Wall Marketing, for quotes.
  name: Wall Marketing Quotes API
  slug: wall-marketing-quotes-api
- baseURL: https://www.wall.marketing/api/v1
  baseurl_source: declared
  description: The Venues API from Wall Marketing, for venues.
  name: Wall Marketing Venues API
  slug: wall-marketing-venues-api
- baseURL: https://www.wall.marketing/api/v1
  baseurl_source: declared
  description: The Webhooks API from Wall Marketing, for webhooks.
  name: Wall Marketing Webhooks API
  slug: wall-marketing-webhooks-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/wall-marketing/capabilities/wall-marketing-capability-edges.yml
  title: Wall Marketing Business Capability Map
  type: CapabilityMap
  url: capabilities/wall-marketing-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wall-marketing/agentic-access/wall-marketing-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wall-marketing-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/wall-marketing/rules/wall-marketing-rules.yml
  title: ''
  type: Spectral
  url: rules/wall-marketing-rules.yml
- group: design
  href: https://artifacts.apis.io/wall-marketing/json-ld/wall-marketing-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wall-marketing-context.jsonld
- group: design
  href: https://artifacts.apis.io/wall-marketing/vocabulary/wall-marketing-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wall-marketing-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wall-marketing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wall-marketing/data-model/wall-marketing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wall-marketing-data-model.yml
- group: design
  href: https://artifacts.apis.io/wall-marketing/conventions/wall-marketing-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wall-marketing-conventions.yml
- group: design
  href: https://artifacts.apis.io/wall-marketing/conventions/wall-marketing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wall-marketing-conventions.yml
- group: design
  href: https://artifacts.apis.io/wall-marketing/errors/wall-marketing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wall-marketing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wall-marketing/conformance/wall-marketing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wall-marketing-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wall-marketing/llms/wall-marketing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wall-marketing-llms.txt
- group: auth
  href: https://artifacts.apis.io/wall-marketing/well-known/wall-marketing-wall-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wall-marketing-wall-security.txt
- group: auth
  href: https://artifacts.apis.io/wall-marketing/well-known/wall-marketing-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wall-marketing-security.txt
- group: agent
  href: https://artifacts.apis.io/wall-marketing/well-known/wall-marketing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wall-marketing-well-known.yml
- group: other
  href: https://artifacts.apis.io/wall-marketing/hosts/wall-marketing-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wall-marketing-hosts.yml
- group: other
  href: https://artifacts.apis.io/wall-marketing/vendors/wall-marketing-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wall-marketing-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wall.marketing/policies/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.wall.marketing/register
- group: auth
  title: ''
  type: Security
  url: https://www.wall.marketing/policies/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wall.marketing/policies/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.wall.marketing/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.wall.marketing/venue-onboarding.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.wall.marketing/developers
- group: auth
  href: https://artifacts.apis.io/wall-marketing/authentication/wall-marketing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wall-marketing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wall-marketing/security/wall-marketing-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wall-marketing-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wall-marketing/security/wall-marketing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wall-marketing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wall.marketing/
created: '2026-11-28'
description: Wall Marketing provides a network of digital advertising screens installed on venue doors and walls, allowing brands to book daily ad placements at eye‑level locations. Advertisers can select venues, upload artwork, and manage campaigns through an online portal, with each screen showing a single ad at a time. The service emphasizes high visibility, no competition for attention, and real‑time campaign monitoring.
image: https://www.wall.marketing/share.png
json_schemas:
- name: Account
  property_count: 11
  slug: wall-marketing-account
- name: Booking
  property_count: 20
  slug: wall-marketing-booking
- name: Creative
  property_count: 11
  slug: wall-marketing-creative
- name: Quote
  property_count: 10
  slug: wall-marketing-quote
- name: Report
  property_count: 10
  slug: wall-marketing-report
- name: Venue
  property_count: 19
  slug: wall-marketing-venue
jsonld:
- class_count: 7
  name: Wall Marketing Context
  property_count: 57
  slug: wall-marketing-context
layout: provider
modified: '2026-11-28'
name: Wall Marketing
nav: Providers
network: true
overview: 'Wall Marketing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Account API, Bookings API, Creatives API, and 3 more. Tagged areas include Advertising, Digital Out Of Home, Marketing, and Venue.


  The Wall Marketing catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wall Marketing''s developer surface includes signup flow, engineering blog, getting-started guide, API reference, authentication, and 23 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Wall Marketing API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 3
  slug: wall-marketing-rules
score:
  band: developing
  composite: 45.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.23
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 35.6
    contract_quality: 70.6
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Wall Marketing Authentication
  slug: wall-marketing-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Wall Marketing Domain Security
  slug: wall-marketing-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Wall Marketing Vulnerability Disclosure
  slug: wall-marketing-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 2
skills:
- name: wall-marketing-create-and-preview-creative
  slug: wall-marketing-create-and-preview-creative
  url: https://artifacts.apis.io/wall-marketing/skills/wall-marketing-create-and-preview-creative.md
- name: wall-marketing-create-quote
  slug: wall-marketing-create-quote
  url: https://artifacts.apis.io/wall-marketing/skills/wall-marketing-create-quote.md
slug: wall-marketing
tags:
- Advertising
- Digital Out Of Home
- Marketing
- Venue
website: https://wall.marketing/
---
