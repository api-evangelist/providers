---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Intralinks Agentic Access
  operation_count: 30
  slug: intralinks-agentic-access
  summary_line: 30 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.intralinks.com/v2
  baseurl_source: spec
  description: The Authentication API from Intralinks — 2 operation(s) for authentication.
  name: Intralinks Authentication API
  slug: intralinks-authentication-api
- baseURL: https://api.intralinks.com/v2
  baseurl_source: spec
  description: The Custom Fields API from Intralinks — 1 operation(s) for custom fields.
  name: Intralinks Custom Fields API
  slug: intralinks-custom-fields-api
- baseURL: https://api.intralinks.com/v2
  baseurl_source: spec
  description: The Documents API from Intralinks — 3 operation(s) for documents.
  name: Intralinks Documents API
  slug: intralinks-documents-api
- baseURL: https://api.intralinks.com/v2
  baseurl_source: spec
  description: The Folders API from Intralinks — 2 operation(s) for folders.
  name: Intralinks Folders API
  slug: intralinks-folders-api
- baseURL: https://api.intralinks.com/v2
  baseurl_source: spec
  description: The Groups API from Intralinks — 3 operation(s) for groups.
  name: Intralinks Groups API
  slug: intralinks-groups-api
- baseURL: https://api.intralinks.com/v2
  baseurl_source: spec
  description: The Permissions API from Intralinks — 1 operation(s) for permissions.
  name: Intralinks Permissions API
  slug: intralinks-permissions-api
- baseURL: https://api.intralinks.com/v2
  baseurl_source: spec
  description: The Splash API from Intralinks — 1 operation(s) for splash.
  name: Intralinks Splash API
  slug: intralinks-splash-api
- baseURL: https://api.intralinks.com/v2
  baseurl_source: spec
  description: The Workspaces API from Intralinks — 2 operation(s) for workspaces.
  name: Intralinks Workspaces API
  slug: intralinks-workspaces-api
artifact_total: 37
collections:
- collection_type: open
  name: Intralinks API
  slug: open-intralinks-api
- collection_type: open
  name: Intralinks Authentication API
  slug: open-intralinks-authentication-api
- collection_type: open
  name: Intralinks Authentication Custom Fields API
  slug: open-intralinks-custom-fields-api
- collection_type: open
  name: Intralinks Authentication Documents API
  slug: open-intralinks-documents-api
- collection_type: open
  name: Intralinks Authentication Folders API
  slug: open-intralinks-folders-api
- collection_type: open
  name: Intralinks Authentication Groups API
  slug: open-intralinks-groups-api
- collection_type: open
  name: Intralinks Authentication Permissions API
  slug: open-intralinks-permissions-api
- collection_type: open
  name: Intralinks Authentication Splash API
  slug: open-intralinks-splash-api
- collection_type: open
  name: Intralinks Authentication Workspaces API
  slug: open-intralinks-workspaces-api
common:
- group: design
  href: https://artifacts.apis.io/intralinks/rules/intralinks-rules.yml
  title: ''
  type: Spectral
  url: rules/intralinks-rules.yml
- group: design
  href: https://artifacts.apis.io/intralinks/rules/intralinks-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/intralinks-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/intralinks/vocabulary/intralinks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/intralinks-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/intralinks/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/intralinks/data-model/intralinks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/intralinks-data-model.yml
- group: design
  href: https://artifacts.apis.io/intralinks/errors/intralinks-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/intralinks-problem-types.yml
- group: design
  href: https://artifacts.apis.io/intralinks/conformance/intralinks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/intralinks-conformance.yml
- group: agent
  href: https://artifacts.apis.io/intralinks/well-known/intralinks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/intralinks-well-known.yml
- group: other
  href: https://artifacts.apis.io/intralinks/hosts/intralinks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/intralinks-hosts.yml
- group: build
  href: https://artifacts.apis.io/intralinks/integrations/intralinks-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/intralinks-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/intralinks/vendors/intralinks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/intralinks-vendors.yml
- group: build
  href: https://artifacts.apis.io/intralinks/packages/intralinks-packages.yml
  title: ''
  type: SDKs
  url: packages/intralinks-packages.yml
- group: build
  href: https://artifacts.apis.io/intralinks/packages/intralinks-packages.yml
  title: ''
  type: Packages
  url: packages/intralinks-packages.yml
- group: commercial
  href: https://artifacts.apis.io/intralinks/plans/intralinks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/intralinks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/intralinks/rate-limits/intralinks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/intralinks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/intralinks/finops/intralinks-finops.yml
  title: ''
  type: FinOps
  url: finops/intralinks-finops.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://www.intralinks.com/rss.xml
- group: company
  title: ''
  type: Website
  url: https://www.intralinks.com/
- group: other
  href: https://artifacts.apis.io/intralinks/capabilities/intralinks-capability-edges.yml
  title: Intralinks Business Capability Map
  type: CapabilityMap
  url: capabilities/intralinks-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/intralinks/agentic-access/intralinks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/intralinks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/intralinks/security/intralinks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/intralinks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/intralinks/authentication/intralinks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/intralinks-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ssc-intralinks
- group: start
  title: Intralinks Developer Portal
  type: Portal
  url: https://developers.intralinks.com
- group: docs
  title: Intralinks API Documentation
  type: Documentation
  url: https://developers.intralinks.com/swagger/
- group: operate
  title: Intralinks API Support
  type: Support
  url: https://support.intralinks.com/hc/en-us/sections/17037626903707-Intralinks-APIs
- group: start
  title: Intralinks APIs and Platform Accelerators
  type: GettingStarted
  url: https://www.intralinks.com/why-intralinks/apis-deployment
created: '2025-01-01'
description: SS&C Intralinks provides AI‑powered M&A dealmaking solutions, including secure virtual data rooms, document management, and compliance tools that enable seamless due diligence and secure financial transaction workflows across enterprises. The platform offers APIs for programmatic access to workspaces, documents, folders, groups, users, and permissions, facilitating integration with enterprise document management and deal workflow systems. It supports AI‑enhanced search, granular permissions, and audit trails for regulated industries.
finops:
- has_sources: false
  method: generated
  name: Intralinks Finops
  primary_unit: request
  service_category: API
  slug: intralinks-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/intralinks.png
json_schemas:
- name: Intralinks Custom Field
  property_count: 5
  slug: custom-field
- name: Intralinks Document
  property_count: 11
  slug: document
- name: Intralinks Folder
  property_count: 8
  slug: folder
- name: Intralinks Group
  property_count: 8
  slug: group
- name: Intralinks Permission
  property_count: 4
  slug: permission
- name: Intralinks Splash Screen
  property_count: 4
  slug: splash
- name: Intralinks User
  property_count: 8
  slug: user
- name: Intralinks Workspace
  property_count: 9
  slug: workspace
jsonld:
- class_count: 0
  name: Intralinks Context
  property_count: 8
  slug: intralinks-context
layout: provider
modified: '2026-10-06'
name: Intralinks
nav: Providers
network: true
overview: 'Intralinks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Authentication API, Custom Fields API, Documents API, and 5 more. Tagged areas include Document Management, Secure File Sharing, Virtual Data Room, AI Dealmaking, and Compliance.


  The Intralinks catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Intralinks'' developer surface includes authentication, developer portal, documentation, support, getting-started guide, and 22 more developer resources.'
plans:
- name: Intralinks Plans Pricing
  plan_count: 3
  slug: intralinks-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Intralinks Rate Limits
  slug: intralinks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Intralinks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: intralinks-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Intralinks API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 7
  slug: intralinks-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.23
  coverage:
    artifact_dirs: 30
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 6.4
    contract_governance: 22.0
    contract_quality: 66.3
    developer_ergonomics: 50.6
    discoverability: 57.1
    operational_transparency: 7.1
  previous_composite: 36.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/intralinks/intralinks-2026-06-20T183611.png
security:
- kind: authentication
  name: Intralinks Authentication
  slug: intralinks-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Intralinks Domain Security
  slug: intralinks-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 3
skills:
- name: intralinks-create-and-list-folders
  slug: intralinks-create-and-list-folders
  url: https://artifacts.apis.io/intralinks/skills/intralinks-create-and-list-folders.md
- name: intralinks-permissions-manage
  slug: intralinks-permissions-manage
  url: https://artifacts.apis.io/intralinks/skills/intralinks-permissions-manage.md
- name: intralinks-upload-and-download-document
  slug: intralinks-upload-and-download-document
  url: https://artifacts.apis.io/intralinks/skills/intralinks-upload-and-download-document.md
slug: intralinks
tags:
- Document Management
- Secure File Sharing
- Virtual Data Room
- AI Dealmaking
- Compliance
- Secure Collaboration
- Enterprise Integration
- Cloud Services
website: https://www.intralinks.com/
---
