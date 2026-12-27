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
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Tiled Agentic Access
  operation_count: 22
  slug: tiled-agentic-access
  summary_line: 22 operations · 6 acting
api_count: 2
apis:
- description: Remote Model Context Protocol server that lets AI assistants such as Claude or ChatGPT build and edit Tiled microapps; users connect with their own Tiled sign-in (OAuth, authorization server v1.tiled.
  name: Tiled MCP
  slug: tiled-mcp
- baseURL: https://v1.tiled.co
  baseurl_source: declared
  description: The analytics API from Tiled, for analytics.
  name: Tiled Analytics API
  slug: tiled-analytics-api
- baseURL: https://v1.tiled.co
  baseurl_source: declared
  description: The embed API from Tiled, for embed.
  name: Tiled Embed API
  slug: tiled-embed-api
- baseURL: https://v1.tiled.co
  baseurl_source: declared
  description: The microapps API from Tiled, for microapps.
  name: Tiled Microapps API
  slug: tiled-microapps-api
- baseURL: https://v1.tiled.co
  baseurl_source: declared
  description: The personalization API from Tiled, for personalization.
  name: Tiled Personalization API
  slug: tiled-personalization-api
- baseURL: https://v1.tiled.co
  baseurl_source: declared
  description: The sharedmicroapps API from Tiled, for sharedmicroapps.
  name: Tiled Sharedmicroapps API
  slug: tiled-sharedmicroapps-api
- baseURL: https://v1.tiled.co
  baseurl_source: declared
  description: The universal link API from Tiled, for universal link.
  name: Tiled universal link API
  slug: tiled-universal-link-api
- baseURL: https://v1.tiled.co
  baseurl_source: declared
  description: The users API from Tiled, for users.
  name: Tiled Users API
  slug: tiled-users-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/tiled/agentic-access/tiled-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tiled-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tiled/rules/tiled-rules.yml
  title: ''
  type: Spectral
  url: rules/tiled-rules.yml
- group: design
  href: https://artifacts.apis.io/tiled/json-ld/tiled-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tiled-context.jsonld
- group: design
  href: https://artifacts.apis.io/tiled/vocabulary/tiled-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tiled-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tiled/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tiled/data-model/tiled-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tiled-data-model.yml
- group: design
  href: https://artifacts.apis.io/tiled/components/tiled-components.yml
  title: ''
  type: Components
  url: components/tiled-components.yml
- group: operate
  href: https://artifacts.apis.io/tiled/changelog/tiled-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tiled-changelog.yml
- group: design
  href: https://artifacts.apis.io/tiled/conventions/tiled-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tiled-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.tiled.co/
- group: auth
  href: https://artifacts.apis.io/tiled/authentication/tiled-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tiled-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tiled.co/
- group: design
  href: https://artifacts.apis.io/tiled/lifecycle/tiled-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tiled-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tiled/errors/tiled-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tiled-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tiled/conformance/tiled-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tiled-conformance.yml
- group: other
  href: https://artifacts.apis.io/tiled/overlays/tiled-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tiled-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/tiled/mcp/tiled-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tiled-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tiled/well-known/tiled-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tiled-well-known.yml
- group: other
  href: https://artifacts.apis.io/tiled/hosts/tiled-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tiled-hosts.yml
- group: build
  href: https://artifacts.apis.io/tiled/integrations/tiled-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/tiled-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/tiled/vendors/tiled-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tiled-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://tiled.co
- group: auth
  href: https://artifacts.apis.io/tiled/security/tiled-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/tiled-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/tiled/security/tiled-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tiled-domain-security.yml
- group: operate
  title: ''
  type: Support
  url: https://support.tiled.co/
- group: start
  title: ''
  type: GettingStarted
  url: https://support.tiled.co/getting-started
- group: operate
  title: ''
  type: ChangeLog
  url: https://support.tiled.co/whats-new
- group: start
  title: ''
  type: Login
  url: https://app.tiled.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tiled.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tiled.co/t-c/current
created: '2026-12-23'
description: 'Tiled is a US-based no-code platform, founded in 2016, for building and sharing interactive content experiences it calls microapps: interactive pitch decks, customer proposals, sales playbooks, employee training and marketing content. Teams build microapps in the Tiled Builder or with Tiled AI (including a Tiled MCP for connected AI tools), sync designs from Figma and Adobe XD, manage them in libraries, share them, and track engagement through sharing and analytics, with integrations into sales and content tools such as Salesloft and Seismic.'
image: https://support.tiled.co/hs-fs/hubfs/logo-horizontal_k-3.png?width=100&height=21&name=logo-horizontal_k-3.png
json_schemas:
- name: Instance
  property_count: 3
  slug: tiled-instance
- name: PersonalizationInfo
  property_count: 2
  slug: tiled-personalization-info
- name: SharedMicroapp
  property_count: 13
  slug: tiled-shared-microapp
- name: SharingMicroapp
  property_count: 6
  slug: tiled-sharing-microapp
- name: User
  property_count: 10
  slug: tiled-user
- name: UsersPage
  property_count: 7
  slug: tiled-users-page
jsonld:
- class_count: 23
  name: Tiled Context
  property_count: 58
  slug: tiled-context
layout: provider
modified: '2026-12-24'
name: Tiled
nav: Providers
network: true
overview: 'Tiled publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Analytics API, Embed API, Microapps API, and 5 more. Tagged areas include Company, No-Code, Interactive Content, Micro Apps, and Sales Enablement.


  The Tiled catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Tiled''s developer surface includes changelog, authentication, support, getting-started guide, and 26 more developer resources.'
plans:
- name: Tiled Plans Pricing
  plan_count: 0
  slug: tiled-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: Tiled Rate Limits
  slug: tiled-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Tiled API Rules
  rule_count: 56
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 11
  slug: tiled-rules
score:
  band: developing
  composite: 47.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.83
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 40.4
    contract_governance: 35.6
    contract_quality: 67.4
    developer_ergonomics: 39.0
    discoverability: 68.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Tiled Authentication
  slug: tiled-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Tiled Domain Security
  slug: tiled-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Tiled Trust Center
  slug: tiled-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: tiled-export-account-users
  slug: tiled-export-account-users
  url: https://artifacts.apis.io/tiled/skills/tiled-export-account-users.md
- name: tiled-personalize-and-share-microapp
  slug: tiled-personalize-and-share-microapp
  url: https://artifacts.apis.io/tiled/skills/tiled-personalize-and-share-microapp.md
- name: tiled-report-microapp-engagement
  slug: tiled-report-microapp-engagement
  url: https://artifacts.apis.io/tiled/skills/tiled-report-microapp-engagement.md
slug: tiled
tags:
- Company
- No-Code
- Interactive Content
- Micro Apps
- Sales Enablement
- Marketing
- Content Management
- Artificial Intelligence
website: https://tiled.co
---
