---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Buy a Hokai listing, a guide spot or buyer leads without an account.
  name: Hokai Vendor Buying API
  slug: hokai-vendor-buying-api
- description: 'Hokai API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-11-11); not the provider''s own document.'
  name: Hokai API
  slug: hokai-io-api
artifact_total: 14
common:
- group: commercial
  href: https://artifacts.apis.io/hokai-io/plans/hokai-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hokai-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hokai-io/rules/hokai-io-rules.yml
  title: ''
  type: Spectral
  url: rules/hokai-io-rules.yml
- group: design
  href: https://artifacts.apis.io/hokai-io/json-ld/hokai-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hokai-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/hokai-io/vocabulary/hokai-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hokai-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/hokai-io/data-model/hokai-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hokai-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/hokai-io/changelog/hokai-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hokai-io-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://hokai.io/privacy
- group: design
  href: https://artifacts.apis.io/hokai-io/conformance/hokai-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hokai-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hokai-io/llms/hokai-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hokai-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/hokai-io/well-known/hokai-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hokai-io-security.txt
- group: agent
  href: https://artifacts.apis.io/hokai-io/well-known/hokai-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hokai-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hokai-io/hosts/hokai-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hokai-io-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://hokai.io/docs/directory/pricing-models
- group: company
  title: ''
  type: Newsroom
  url: https://hokai.io/directory/skills/media
- group: start
  title: ''
  type: DeveloperPortal
  url: https://hokai.io/directory/skills/developer
- group: docs
  title: ''
  type: APIReference
  url: https://hokai.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/hokai-io/security/hokai-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hokai-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/hokai-io/security/hokai-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hokai-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hokai-io/security/hokai-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hokai-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hokai.io/
- group: docs
  title: ''
  type: Documentation
  url: https://hokai.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://hokai.io/docs/getting-started/welcome-to-hokai
- group: operate
  title: ''
  type: Support
  url: https://hokai.io/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hokai.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hokai.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://hokai.io/guides
created: '2026-11-11'
description: Hokai is an AI‑driven discovery platform that helps users find the right artificial‑intelligence tools, models, agents, skills, and services for their specific needs. The site offers a searchable directory, personalized smart‑match recommendations, guides, and detailed documentation to assist developers, businesses, and hobbyists in selecting and integrating AI solutions. It provides onboarding resources, pricing information, and security policies, positioning itself as a comprehensive hub for AI tool exploration and adoption.
image: https://hokai.io/og.png
json_schemas:
- name: PostApiAgentGuideSpotRequest
  property_count: 7
  slug: hokai-io-post-api-agent-guide-spot-request
- name: PostApiAgentGuideSpotResponse
  property_count: 1
  slug: hokai-io-post-api-agent-guide-spot-response
- name: PostApiAgentLeadsRequest
  property_count: 4
  slug: hokai-io-post-api-agent-leads-request
- name: PostApiAgentLeadsResponse
  property_count: 1
  slug: hokai-io-post-api-agent-leads-response
- name: PostApiAgentListingRequest
  property_count: 5
  slug: hokai-io-post-api-agent-listing-request
- name: PostApiListingBadgeRequest
  property_count: 4
  slug: hokai-io-post-api-listing-badge-request
jsonld:
- class_count: 8
  name: Hokai Io Context
  property_count: 12
  slug: hokai-io-context
layout: provider
modified: '2026-11-11'
name: Hokai
nav: Providers
network: true
overview: 'Hokai is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Directory, Discovery, Tools, and Platform.


  The Hokai catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hokai''s developer surface includes changelog, pricing, API reference, documentation, getting-started guide, support, engineering blog, and 19 more developer resources.'
plans:
- name: Hokai Plans Pricing
  plan_count: 15
  slug: hokai-io-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Hokai API Rules
  rule_count: 46
  severity_counts:
    error: 43
    hint: 0
    info: 2
    warn: 1
  slug: hokai-io-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.92
      facet: regulatory
      mean: 15.1
      score: 27.9
      weight: 0.15
    base: 40.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.5
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 44.2
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hokai-io/hokai-io-2026-12-08T214837.png
security:
- kind: domain-security
  name: Hokai Domain Security
  slug: hokai-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hokai Vulnerability Disclosure
  slug: hokai-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Hokai Trust Center
  slug: hokai-io-trust-center
  summary_line: trust center published
slug: hokai-io
tags:
- Artificial Intelligence
- Directory
- Discovery
- Tools
- Platform
website: https://hokai.io/
---
