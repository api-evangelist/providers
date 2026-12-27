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
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: UGC VZ Agentic Access
  operation_count: 5
  slug: ugc-vz-de-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://ugc-vz.de
  baseurl_source: declared
  description: Oeffentliche Creator-Suche und -Profile.
  name: UGC VZ Creators API
  slug: ugc-vz-de-creators-api
- baseURL: https://ugc-vz.de
  baseurl_source: declared
  description: Vokabular und Hilfsendpunkte.
  name: UGC VZ Meta API
  slug: ugc-vz-de-meta-api
- baseURL: https://ugc-vz.de
  baseurl_source: declared
  description: Kontaktanfragen (loesen echte E-Mails aus).
  name: UGC VZ Outreach API
  slug: ugc-vz-de-outreach-api
artifact_total: 11
common:
- group: agent
  href: https://artifacts.apis.io/ugc-vz-de/agentic-access/ugc-vz-de-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ugc-vz-de-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/ugc-vz-de/rules/ugc-vz-de-rules.yml
  title: ''
  type: Spectral
  url: rules/ugc-vz-de-rules.yml
- group: design
  href: https://artifacts.apis.io/ugc-vz-de/json-ld/ugc-vz-de-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ugc-vz-de-context.jsonld
- group: design
  href: https://artifacts.apis.io/ugc-vz-de/vocabulary/ugc-vz-de-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ugc-vz-de-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ugc-vz-de/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ugc-vz-de/data-model/ugc-vz-de-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ugc-vz-de-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ugc-vz-de/authentication/ugc-vz-de-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ugc-vz-de-authentication.yml
- group: design
  href: https://artifacts.apis.io/ugc-vz-de/errors/ugc-vz-de-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ugc-vz-de-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ugc-vz-de/conformance/ugc-vz-de-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ugc-vz-de-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ugc-vz-de/llms/ugc-vz-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ugc-vz-de-llms.txt
- group: other
  href: https://artifacts.apis.io/ugc-vz-de/a2a/ugc-vz-de-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ugc-vz-de-a2a.yml
- group: build
  href: https://artifacts.apis.io/ugc-vz-de/mcp/ugc-vz-de-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/ugc-vz-de-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/ugc-vz-de/mcp/ugc-vz-de-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ugc-vz-de-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ugc-vz-de/well-known/ugc-vz-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ugc-vz-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/ugc-vz-de/hosts/ugc-vz-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ugc-vz-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/ugc-vz-de/vendors/ugc-vz-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ugc-vz-de-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ugc-vz-de/security/ugc-vz-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ugc-vz-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ugc-vz.de/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ugc-vz.de/developers
- group: docs
  title: ''
  type: APIReference
  url: https://ugc-vz.de/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://ugc-vz.de/brand?tab=signup
- group: operate
  title: ''
  type: Support
  url: https://ugc-vz.de/contact
- group: company
  title: ''
  type: Blog
  url: https://famefact.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ugcvz
- group: commercial
  title: ''
  type: Pricing
  url: https://ugc-vz.de/preise
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ugc-vz.de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ugc-vz.de/datenschutz
created: '2026-11-27'
description: UGC VZ is a Berlin‑based platform that connects brands with authentic creators across Germany, Austria and Switzerland to run view‑based video campaigns. It offers fixed‑budget, no‑subscription campaigns where creators earn per 1,000 views, while brands benefit from streamlined briefing, posting, review and billing. The service is built by the team behind the social‑media agency famefact and operates under the track by track GmbH umbrella, providing transparent pricing, creator‑friendly terms, and optional agency support.
image: https://ugc-vz.de/og-image.png
json_schemas:
- name: CreatorSummary
  property_count: 8
  slug: ugc-vz-de-creator-summary
jsonld:
- class_count: 2
  name: Ugc Vz De Context
  property_count: 15
  slug: ugc-vz-de-context
layout: provider
mcp_servers:
- description: Remote MCP server at ugc-vz.de.
  name: UGC VZ MCP Server
  slug: ugc-vz-de-mcp-yml
modified: '2026-11-27'
name: UGC VZ
nav: Providers
network: true
overview: 'UGC VZ publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Creators API, Meta API, and Outreach API. Tagged areas include Company, UGC, Video Marketing, Creator Economy, and DACH.


  The UGC VZ catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UGC VZ''s developer surface includes authentication, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: UGC VZ API Rules
  rule_count: 57
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 1
  slug: ugc-vz-de-rules
score:
  band: developing
  composite: 42.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.82
  coverage:
    artifact_dirs: 23
    catalog_earned: 56.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 35.6
    contract_quality: 63.3
    developer_ergonomics: 48.3
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: first-party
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: UGC VZ Authentication
  slug: ugc-vz-de-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: UGC VZ Domain Security
  slug: ugc-vz-de-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: search-creators
  slug: ugc-vz-de-search_creators
  url: https://artifacts.apis.io/ugc-vz-de/skills/ugc-vz-de-search_creators.md
slug: ugc-vz-de
tags:
- Company
- UGC
- Video Marketing
- Creator Economy
- DACH
website: https://ugc-vz.de/
---
