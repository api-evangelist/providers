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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Aspora does not publish a public developer API, SDK, or API documentation.
  name: Aspora API
  slug: aspora-api-2
- baseURL: https://api.frill.co
  baseurl_source: declared
  description: Aspora API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-08); not the provider's own document.
  name: Aspora API
  slug: aspora-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/aspora/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aspora/rules/aspora-rules.yml
  title: ''
  type: Spectral
  url: rules/aspora-rules.yml
- group: design
  href: https://artifacts.apis.io/aspora/json-ld/aspora-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aspora-context.jsonld
- group: design
  href: https://artifacts.apis.io/aspora/vocabulary/aspora-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aspora-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/aspora/data-model/aspora-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aspora-data-model.yml
- group: design
  href: https://artifacts.apis.io/aspora/conventions/aspora-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aspora-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aspora/authentication/aspora-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aspora-authentication.yml
- group: design
  href: https://artifacts.apis.io/aspora/conformance/aspora-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aspora-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aspora/llms/aspora-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aspora-llms.txt
- group: agent
  href: https://artifacts.apis.io/aspora/well-known/aspora-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aspora-well-known.yml
- group: other
  href: https://artifacts.apis.io/aspora/hosts/aspora-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aspora-hosts.yml
- group: build
  href: https://artifacts.apis.io/aspora/integrations/aspora-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aspora-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aspora/vendors/aspora-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aspora-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.aspora.com/press
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.frill.co/api/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://developers.frill.co/
- group: company
  title: ''
  type: Website
  url: https://www.aspora.com/
- group: company
  title: ''
  type: Blog
  url: https://www.aspora.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.aspora.com/help
- group: operate
  title: ''
  type: Roadmap
  url: https://aspora.frill.co/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aspora.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aspora.com/terms-of-use
- group: auth
  href: https://artifacts.apis.io/aspora/security/aspora-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aspora-domain-security.yml
coverage:
  detail: Aspora does not publish a public developer API, SDK, or API documentation.
  evidence:
  - status: 200
    url: https://www.aspora.com/
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: Aspora is a cross-border fintech serving the Non-Resident Indian (NRI) diaspora, offering money transfers from the USA, UK, and UAE to India at near-mid-market ("Google") rates, NRE/NRO bank account opening, and digital gold investing, with multi-currency savings, bill payments, and EMI/SIP automation on its roadmap. The company reports over 1 million users moving more than $2 billion, with proactive fraud detection, 256-bit encryption, and funds held at regulated institutions. Formerly known as Vance, Aspora is a consumer mobile application (iOS and Android) and does not publish a public developer API, SDK, or API documentation. This profile was surfaced as a Greylock portfolio company and enriched by the API Evangelist pipeline from Aspora's public web surface (identity, links, and probed domain security).
image: https://www.aspora.com/images/android-chrome-512x512.png
json_schemas:
- name: DeleteV1AnnouncementsAnnouncementidxResponse
  property_count: 2
  slug: aspora-delete-v1-announcements-announcementidx-response
- name: GetIdeasResponse
  property_count: 33
  slug: aspora-get-ideas-response
- name: PostV1AnnouncementsAnnouncementidxRequest
  property_count: 6
  slug: aspora-post-v1-announcements-announcementidx-request
- name: PostV1AnnouncementsRequest
  property_count: 6
  slug: aspora-post-v1-announcements-request
- name: PostV1IdeasIdeaidxRequest
  property_count: 9
  slug: aspora-post-v1-ideas-ideaidx-request
- name: PostV1IdeasRequest
  property_count: 9
  slug: aspora-post-v1-ideas-request
jsonld:
- class_count: 14
  name: Aspora Context
  property_count: 43
  slug: aspora-context
layout: provider
modified: '2026-07-18'
name: Aspora
nav: Providers
network: true
overview: 'Aspora is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Remittances, Cross-Border Payments, and Money Transfer.


  The Aspora catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Aspora''s developer surface includes authentication, getting-started guide, documentation, engineering blog, support, and 18 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Aspora API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: aspora-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 20.4
      score: 17.7
      weight: 0.15
    base: 29.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.1
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.3
    developer_ergonomics: 45.8
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 29.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aspora/aspora-2026-07-25T201434.png
security:
- kind: authentication
  name: Aspora Authentication
  slug: aspora-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Aspora Domain Security
  slug: aspora-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: aspora-main
  slug: aspora-main
  url: https://artifacts.apis.io/aspora/skills/aspora-main.md
slug: aspora
tags:
- Company
- Fintech
- Remittances
- Cross-Border Payments
- Money Transfer
- Banking
- Digital Gold
- Consumer Finance
- India
website: https://www.aspora.com/
---
