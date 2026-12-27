---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 0
  name: Glide Agentic Access
  operation_count: 27
  slug: glide-agentic-access
  summary_line: 27 operations · 15 acting
api_count: 1
apis:
- baseURL: https://api.glideapps.com
  baseurl_source: declared
  description: The Apps API from Glide, for apps.
  name: Glide Apps API
  slug: glide-apps-api
- baseURL: https://api.glideapps.com
  baseurl_source: declared
  description: The Jobs API from Glide, for jobs.
  name: Glide Jobs API
  slug: glide-jobs-api
- baseURL: https://api.glideapps.com
  baseurl_source: declared
  description: The Me API from Glide, for me.
  name: Glide Me API
  slug: glide-me-api
- baseURL: https://api.glideapps.com
  baseurl_source: declared
  description: The Stashes API from Glide, for stashes.
  name: Glide Stashes API
  slug: glide-stashes-api
- baseURL: https://api.glideapps.com
  baseurl_source: declared
  description: The Tables API from Glide, for tables.
  name: Glide Tables API
  slug: glide-tables-api
artifact_total: 13
common:
- group: agent
  href: https://artifacts.apis.io/glide/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/glide/agentic-access/glide-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/glide-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/glide/plans/glide-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/glide-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/glide/rules/glide-rules.yml
  title: ''
  type: Spectral
  url: rules/glide-rules.yml
- group: design
  href: https://artifacts.apis.io/glide/vocabulary/glide-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/glide-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/glide/data-model/glide-data-model.yml
  title: ''
  type: DataModel
  url: data-model/glide-data-model.yml
- group: operate
  href: https://artifacts.apis.io/glide/changelog/glide-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/glide-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.glideapps.com/security-center
- group: auth
  href: https://artifacts.apis.io/glide/authentication/glide-authentication.yml
  title: ''
  type: Authentication
  url: authentication/glide-authentication.yml
- group: design
  href: https://artifacts.apis.io/glide/errors/glide-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/glide-problem-types.yml
- group: design
  href: https://artifacts.apis.io/glide/conformance/glide-conformance.yml
  title: ''
  type: Conformance
  url: conformance/glide-conformance.yml
- group: agent
  href: https://artifacts.apis.io/glide/llms/glide-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/glide-llms.txt
- group: other
  href: https://artifacts.apis.io/glide/a2a/glide-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/glide-a2a.yml
- group: auth
  href: https://artifacts.apis.io/glide/well-known/glide-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/glide-help-security.txt
- group: agent
  href: https://artifacts.apis.io/glide/well-known/glide-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/glide-well-known.yml
- group: other
  href: https://artifacts.apis.io/glide/hosts/glide-hosts.yml
  title: ''
  type: Hosts
  url: hosts/glide-hosts.yml
- group: other
  href: https://artifacts.apis.io/glide/vendors/glide-vendors.yml
  title: ''
  type: Vendors
  url: vendors/glide-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.glideapps.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.glideapps.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/glideapps
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.glideapps.com/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.glideapps.com/docs/reference/values
- group: start
  title: ''
  type: GettingStarted
  url: https://www.glideapps.com/byoa/llms.txt
- group: auth
  href: https://artifacts.apis.io/glide/security/glide-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/glide-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/glide/security/glide-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/glide-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.glideapps.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.glideapps.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.glideapps.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.glideapps.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.glideapps.com/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.glideapps.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.glideapps.com/blog
created: '2026-12-02'
description: Glide is a low-code, no-code platform that enables users to build powerful mobile and web applications directly from spreadsheets and data sources. By turning spreadsheets into beautiful, intelligent apps, Glide empowers businesses to create internal tools, dashboards, and customer‑facing solutions without writing code. The platform offers a range of templates, integrations, and enterprise features, supporting use cases such as inventory management, procurement, logistics, and CRM. Glide emphasizes rapid development, collaboration, and scalability, making app creation accessible to non‑technical teams while providing robust security and compliance certifications.
image: https://www.glideapps.com/opengraph-image-dxwb7g.jpg?opengraph-image.0mot73jo-5ozn.jpg
json_schemas:
- name: A_collection_of_row_objects
  property_count: 0
  slug: glide-a-collection-of-row-objects
- name: A_row_object_conforming_to_
  property_count: 0
  slug: glide-a-row-object-conforming-to
layout: provider
modified: '2026-12-02'
name: Glide
nav: Providers
network: true
overview: 'Glide publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Apps API, Jobs API, Me API, and 2 more. Tagged areas include Company, Low-Code, No-Code, App Builder, and Spreadsheets.


  The Glide catalog on APIs.io includes 1 Spectral governance ruleset.


  Glide''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, pricing, support, and 25 more developer resources.'
plans:
- name: Glide Plans Pricing
  plan_count: 8
  slug: glide-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Glide API Rules
  rule_count: 39
  severity_counts:
    error: 34
    hint: 0
    info: 3
    warn: 2
  slug: glide-rules
score:
  band: strong
  composite: 57.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.17
  coverage:
    artifact_dirs: 23
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 55.6
    developer_ergonomics: 52.8
    discoverability: 85.7
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/glide/glide-2026-12-08T212454.png
security:
- kind: authentication
  name: Glide Authentication
  slug: glide-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Glide Domain Security
  slug: glide-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Glide Trust Center
  slug: glide-trust-center
  summary_line: SOC 2, ISO 27001, FedRAMP, GDPR
slug: glide
tags:
- Company
- Low-Code
- No-Code
- App Builder
- Spreadsheets
website: https://www.glideapps.com/
---
