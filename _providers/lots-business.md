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
  band: agent-ready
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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-12'
api_count: 1
apis:
- description: 'LotsBusiness API as documented publicly: 95 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: LotsBusiness API
  slug: lots-business-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/lots-business/capabilities/lots-business-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/lots-business-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/lots-business/well-known/lots-business-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-business-www-security.txt
- group: commercial
  href: https://artifacts.apis.io/lots-business/plans/lots-business-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lots-business-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/lots-business/rules/lots-business-rules.yml
  title: ''
  type: Spectral
  url: rules/lots-business-rules.yml
- group: design
  href: https://artifacts.apis.io/lots-business/json-ld/lots-business-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lots-business-context.jsonld
- group: design
  href: https://artifacts.apis.io/lots-business/vocabulary/lots-business-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lots-business-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/lots-business/data-model/lots-business-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lots-business-data-model.yml
- group: operate
  href: https://artifacts.apis.io/lots-business/changelog/lots-business-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lots-business-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lotstech.com/security
- group: design
  href: https://artifacts.apis.io/lots-business/conformance/lots-business-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lots-business-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lots-business/llms/lots-business-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lots-business-llms.txt
- group: auth
  href: https://artifacts.apis.io/lots-business/well-known/lots-business-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-business-support-security.txt
- group: auth
  href: https://artifacts.apis.io/lots-business/well-known/lots-business-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lots-business-security.txt
- group: agent
  href: https://artifacts.apis.io/lots-business/well-known/lots-business-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lots-business-well-known.yml
- group: other
  href: https://artifacts.apis.io/lots-business/hosts/lots-business-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lots-business-hosts.yml
- group: other
  href: https://artifacts.apis.io/lots-business/vendors/lots-business-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lots-business-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://support.lots.business/
- group: commercial
  title: ''
  type: Pricing
  url: https://lots.business/pricing
- group: start
  title: ''
  type: Login
  url: https://api.lots.business/login
- group: docs
  title: ''
  type: Documentation
  url: https://api.lots.business/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.lots.business/changelog
- group: company
  title: ''
  type: Blog
  url: https://lots.business/blog
- group: auth
  href: https://artifacts.apis.io/lots-business/security/lots-business-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lots-business-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lots-business/security/lots-business-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lots-business-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://lots.business/
coverage:
  checked: '2026-11-17'
  detail: The provider's documentation is available as markdown, but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://api.lots.business/api/v1/docs?app=lotsbusiness&format=openapi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: LotsBusiness provides a professional website service that integrates Google Business Profile and email for businesses. It offers tools to help new and growing businesses appear professional, be easily found on search and maps, and supports AI assistants like ChatGPT. The platform includes customizable domains, branding assets, and a suite of AI-driven features to streamline online presence and communication.
image: https://lots.business/og-image.png
json_schemas:
- name: PatchApiV1LotsbusinessSitesSiteidRequest
  property_count: 15
  slug: lots-business-patch-api-v1-lotsbusiness-sites-siteid-request
- name: PostApiV1LotsbusinessBusinessesBusinessidGooglePostsRequest
  property_count: 4
  slug: lots-business-post-api-v1-lotsbusiness-businesses-businessid-google-posts-request
- name: PostApiV1LotsbusinessSitesSiteidImportRequest
  property_count: 3
  slug: lots-business-post-api-v1-lotsbusiness-sites-siteid-import-request
- name: PostApiV1LotsbusinessSitesSiteidUploadsRequest
  property_count: 5
  slug: lots-business-post-api-v1-lotsbusiness-sites-siteid-uploads-request
- name: PostApiV1LotsbusinessSitesSiteidVersionsRequest
  property_count: 3
  slug: lots-business-post-api-v1-lotsbusiness-sites-siteid-versions-request
- name: PutApiV1LotsbusinessSitesSiteidContentRequest
  property_count: 5
  slug: lots-business-put-api-v1-lotsbusiness-sites-siteid-content-request
jsonld:
- class_count: 53
  name: Lots Business Context
  property_count: 86
  slug: lots-business-context
layout: provider
modified: '2026-11-17'
name: LotsBusiness
nav: Providers
network: true
overview: 'LotsBusiness is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Business, Websites, Artificial Intelligence, Email, and Branding.


  The LotsBusiness catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  LotsBusiness'' developer surface includes changelog, support, pricing, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: LotsBusiness Plans Pricing
  plan_count: 5
  slug: lots-business-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: LotsBusiness API Rules
  rule_count: 43
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 2
  slug: lots-business-rules
score:
  band: thin
  composite: 33.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 32.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.53
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lots-business/lots-business-2026-12-08T225344.png
security:
- kind: domain-security
  name: LotsBusiness Domain Security
  slug: lots-business-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LotsBusiness Vulnerability Disclosure
  slug: lots-business-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lots-business
tags:
- Business
- Websites
- Artificial Intelligence
- Email
- Branding
website: https://lots.business/
---
