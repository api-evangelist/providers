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
    auth_clarity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The ITOC360 platform provides an API for alert ingestion and management, documented at the GitBook site.
  name: ITOC360 API
  slug: itoc360-api
- description: ITOC360 API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: ITOC360 API
  slug: itoc360-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/itoc360-com/plans/itoc360-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/itoc360-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/itoc360-com/rules/itoc360-com-rules.yml
  title: ''
  type: Spectral
  url: rules/itoc360-com-rules.yml
- group: design
  href: https://artifacts.apis.io/itoc360-com/json-ld/itoc360-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/itoc360-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/itoc360-com/vocabulary/itoc360-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/itoc360-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/itoc360-com/data-model/itoc360-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/itoc360-com-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.itoc360.com/security/
- group: design
  href: https://artifacts.apis.io/itoc360-com/conformance/itoc360-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/itoc360-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/itoc360-com/llms/itoc360-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/itoc360-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/itoc360-com/well-known/itoc360-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/itoc360-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/itoc360-com/hosts/itoc360-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/itoc360-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/itoc360-com/vendors/itoc360-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/itoc360-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/itoc360-com/packages/itoc360-com-packages.yml
  title: ''
  type: SDKs
  url: packages/itoc360-com-packages.yml
- group: build
  href: https://artifacts.apis.io/itoc360-com/packages/itoc360-com-packages.yml
  title: ''
  type: Packages
  url: packages/itoc360-com-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.itoc360.com/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.itoc360.com/news/itoc360-sourceforge-fall-2026-top-performer-award/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.itoc360.com/getting-started/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/itoc360
- group: auth
  href: https://artifacts.apis.io/itoc360-com/security/itoc360-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/itoc360-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/itoc360-com/security/itoc360-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/itoc360-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/itoc360-com/security/itoc360-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/itoc360-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.itoc360.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.itoc360.com
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/itoc360
- group: commercial
  title: ''
  type: Pricing
  url: https://www.itoc360.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.itoc360.com/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.itoc360.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.itoc360.com/terms-and-conditions/
coverage:
  checked: '2026-12-16'
  detail: Documentation is served via GitBook with JavaScript rendering, no machine‑readable OpenAPI spec found.
  evidence:
  - status: 200
    url: https://docs.itoc360.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-16'
description: ITOC360 provides an AI‑first on‑call alert routing and incident management platform. It ingests alerts from monitoring tools, groups duplicates with artificial intelligence, and routes incidents to the appropriate engineer. The service includes chat‑ops integrations for Slack and Teams, status‑page publishing, and supports on‑call scheduling, escalation policies, and incident response workflows. ITOC360 targets DevOps and SRE teams seeking to reduce alert noise and resolve incidents faster, offering a free tier and paid plans starting at $12 per user per month.
json_schemas:
- name: GetGettingStartedQuickstartMdResponse
  property_count: 1
  slug: itoc360-com-get-getting-started-quickstart-md-response
- name: GetIndexMdResponse
  property_count: 3
  slug: itoc360-com-get-index-md-response
jsonld:
- class_count: 2
  name: Itoc360 Com Context
  property_count: 3
  slug: itoc360-com-context
layout: provider
modified: '2026-12-16'
name: ITOC360
nav: Providers
network: true
overview: 'ITOC360 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Incident Management, On-Call, Artificial Intelligence, and DevOps.


  The ITOC360 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ITOC360''s developer surface includes getting-started guide, documentation, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: ITOC360 Plans Pricing
  plan_count: 4
  slug: itoc360-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: ITOC360 API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: itoc360-com-rules
score:
  band: thin
  composite: 38.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 36.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.23
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.8
    catalog_earned_first_party: 12.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 22.0
    contract_quality: 22.2
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.2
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
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ITOC360 Domain Security
  slug: itoc360-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: ITOC360 Vulnerability Disclosure
  slug: itoc360-com-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ITOC360 Trust Center
  slug: itoc360-com-trust-center
  summary_line: ISO 27001
slug: itoc360-com
tags:
- Company
- Incident Management
- On-Call
- Artificial Intelligence
- DevOps
website: https://www.itoc360.com
---
