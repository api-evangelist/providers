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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: false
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
  score: 19.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only JSON API for UK areas, providers and blog posts.
  name: IT Support Directory API
  slug: it-support-directory-api
- baseURL: /api/v1
  baseurl_source: declared
  description: 'Read-only JSON API for IT Support Directory: UK areas, IT support providers and blog posts. No authentication, no writes, no PII. See /api for the feeds, llms.txt and the MCP server that serve the sam'
  name: IT Support Directory API V1 API
  slug: it-support-directory-api-v1-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/itsupport-directory/rules/itsupport-directory-rules.yml
  title: ''
  type: Spectral
  url: rules/itsupport-directory-rules.yml
- group: design
  href: https://artifacts.apis.io/itsupport-directory/json-ld/itsupport-directory-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/itsupport-directory-context.jsonld
- group: design
  href: https://artifacts.apis.io/itsupport-directory/vocabulary/itsupport-directory-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/itsupport-directory-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/itsupport-directory/data-model/itsupport-directory-data-model.yml
  title: ''
  type: DataModel
  url: data-model/itsupport-directory-data-model.yml
- group: design
  href: https://artifacts.apis.io/itsupport-directory/errors/itsupport-directory-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/itsupport-directory-problem-types.yml
- group: design
  href: https://artifacts.apis.io/itsupport-directory/conformance/itsupport-directory-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itsupport-directory-conformance.yml
- group: agent
  href: https://artifacts.apis.io/itsupport-directory/llms/itsupport-directory-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itsupport-directory-llms.txt
- group: other
  href: https://artifacts.apis.io/itsupport-directory/hosts/itsupport-directory-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itsupport-directory-hosts.yml
- group: other
  href: https://artifacts.apis.io/itsupport-directory/vendors/itsupport-directory-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itsupport-directory-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://itsupport.directory/sign-in
- group: auth
  href: https://artifacts.apis.io/itsupport-directory/security/itsupport-directory-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itsupport-directory-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://itsupport.directory
- group: docs
  title: ''
  type: Documentation
  url: https://itsupport.directory/api
- group: company
  title: ''
  type: Blog
  url: https://itsupport.directory/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://itsupport.directory/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://itsupport.directory/terms
created: '2026-11-21'
description: IT Support Directory helps UK businesses find IT support companies and managed service providers across the United Kingdom. The site lists providers with their services, coverage areas, accreditations, reviews, and contact details. All data is sourced from public information and verified by the IT Support Directory team. The platform offers a free read‑only JSON API, Atom feeds, an llms.txt file, and an MCP server for AI agents, all without authentication.
image: https://itsupport.directory/brand/logo-light.png
jsonld:
- class_count: 7
  name: Itsupport Directory Context
  property_count: 42
  slug: itsupport-directory-context
layout: provider
modified: '2026-11-21'
name: IT Support Directory
nav: Providers
network: true
overview: 'IT Support Directory publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include IT Support, Directory, United Kingdom, Managed Service, and Reviews.


  The IT Support Directory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IT Support Directory''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: IT Support Directory API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: itsupport-directory-rules
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 30.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.23
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.8
    catalog_earned_first_party: 0.0
    catalog_gap: 61.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 50.1
    developer_ergonomics: 11.6
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/itsupport-directory/itsupport-directory-2026-12-08T221434.png
security:
- kind: domain-security
  name: IT Support Directory Domain Security
  slug: itsupport-directory-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: itsupport-directory
tags:
- IT Support
- Directory
- United Kingdom
- Managed Service
- Reviews
website: https://itsupport.directory
---
