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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for OpenLegacy TermIQ platform, documented at the API reference page. Uses /api/v1 prefix (enterprise adds /termiq-backend).
  name: OpenLegacy TermIQ API
  slug: openlegacy-termiq-api
- description: OpenLegacy API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: OpenLegacy API
  slug: openlegacy-api
artifact_total: 5
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.openlegacy.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/openlegacy/rules/openlegacy-rules.yml
  title: ''
  type: Spectral
  url: rules/openlegacy-rules.yml
- group: design
  href: https://artifacts.apis.io/openlegacy/vocabulary/openlegacy-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openlegacy-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/openlegacy/authentication/openlegacy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openlegacy-authentication.yml
- group: design
  href: https://artifacts.apis.io/openlegacy/conformance/openlegacy-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openlegacy-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openlegacy/llms/openlegacy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openlegacy-llms.txt
- group: auth
  href: https://artifacts.apis.io/openlegacy/well-known/openlegacy-customer-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openlegacy-customer-security.txt
- group: agent
  href: https://artifacts.apis.io/openlegacy/well-known/openlegacy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openlegacy-well-known.yml
- group: other
  href: https://artifacts.apis.io/openlegacy/hosts/openlegacy-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openlegacy-hosts.yml
- group: other
  href: https://artifacts.apis.io/openlegacy/vendors/openlegacy-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openlegacy-vendors.yml
- group: build
  href: https://artifacts.apis.io/openlegacy/packages/openlegacy-packages.yml
  title: ''
  type: SDKs
  url: packages/openlegacy-packages.yml
- group: build
  href: https://artifacts.apis.io/openlegacy/packages/openlegacy-packages.yml
  title: ''
  type: Packages
  url: packages/openlegacy-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.openlegacy.com/p/support
- group: commercial
  title: ''
  type: Pricing
  url: https://www.openlegacy.com/blog/plans-to-support-legacy-systems
- group: company
  title: ''
  type: Newsroom
  url: https://www.openlegacy.com/news
- group: start
  title: ''
  type: Login
  url: https://edge.openlegacy.com/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.openlegacy.com/whats-new
- group: docs
  title: ''
  type: APIReference
  url: https://www.openlegacy.com/products/ol-termiq/help/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://www.openlegacy.com/resources/briefs/openlegacy-hub-getting-started
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openlegacy
- group: auth
  href: https://artifacts.apis.io/openlegacy/security/openlegacy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openlegacy-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.openlegacy.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.openlegacy.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.openlegacy.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.openlegacy.com/terms
- group: operate
  title: ''
  type: Contact
  url: https://www.openlegacy.com/p/contact
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://www.openlegacy.com/mcp
  - status: 401
    url: https://edge.openlegacy.com/mcp
  - status: 200
    url: https://www.openlegacy.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: partner-login
  state: gated
created: '2026-12-17'
description: OpenLegacy provides a platform that transforms legacy mainframe and packaged applications into AI‑ready, cloud‑native APIs and services. The solution is aimed at large enterprises that need to modernize critical systems—such as core banking, insurance policy processing, manufacturing, and retail—without downtime or full rewrites. It offers automated discovery, integration, and forward‑engineering capabilities to accelerate time‑to‑market and reduce modernization risk.
image: https://www.openlegacy.com/media/71828977-112d-4c41-9106-234a258c99c9.share.jpg
layout: provider
modified: '2026-12-17'
name: OpenLegacy
nav: Providers
network: true
overview: 'OpenLegacy is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Mainframe Modernization, AI‑Ready Services, Legacy Integration, and Enterprise Software.


  The OpenLegacy catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenLegacy''s developer surface includes authentication, support, pricing, changelog, API reference, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: OpenLegacy API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: openlegacy-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 34.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.71
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.8
    catalog_earned_first_party: 0.0
    catalog_gap: 82.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 12.0
    developer_ergonomics: 53.5
    discoverability: 67.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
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
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenLegacy Authentication
  slug: openlegacy-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpenLegacy Domain Security
  slug: openlegacy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: openlegacy
tags:
- Mainframe Modernization
- AI‑Ready Services
- Legacy Integration
- Enterprise Software
website: https://www.openlegacy.com/
---
