---
access_model:
  confidence: high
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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 1
  name: Mesh Agentic Access
  operation_count: 14
  slug: me-sh-agentic-access
  summary_line: 14 operations · 7 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.me.sh
  baseurl_source: declared
  description: The Activity API from Mesh, for activity.
  name: Mesh Activity API
  slug: me-sh-activity-api
- baseURL: https://api.me.sh
  baseurl_source: declared
  description: The Contacts API from Mesh, for contacts.
  name: Mesh Contacts API
  slug: me-sh-contacts-api
- baseURL: https://api.me.sh
  baseurl_source: declared
  description: The Enrichment API from Mesh, for enrichment.
  name: Mesh Enrichment API
  slug: me-sh-enrichment-api
- baseURL: https://api.me.sh
  baseurl_source: declared
  description: The Groups API from Mesh, for groups.
  name: Mesh Groups API
  slug: me-sh-groups-api
- baseURL: https://api.me.sh
  baseurl_source: declared
  description: The Notes API from Mesh, for notes.
  name: Mesh Notes API
  slug: me-sh-notes-api
- baseURL: https://api.me.sh
  baseurl_source: declared
  description: The Reconnect API from Mesh, for reconnect.
  name: Mesh Reconnect API
  slug: me-sh-reconnect-api
- baseURL: https://api.me.sh
  baseurl_source: declared
  description: The Search API from Mesh, for search.
  name: Mesh Search API
  slug: me-sh-search-api
- baseURL: https://api.me.sh
  baseurl_source: declared
  description: The Timeline API from Mesh, for timeline.
  name: Mesh Timeline API
  slug: me-sh-timeline-api
artifact_total: 18
common:
- group: agent
  href: https://artifacts.apis.io/me-sh/agentic-access/me-sh-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/me-sh-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/me-sh/plans/me-sh-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/me-sh-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/me-sh/rules/me-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/me-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/me-sh/vocabulary/me-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/me-sh-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/me-sh/changelog/me-sh-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/me-sh-changelog.yml
- group: design
  href: https://artifacts.apis.io/me-sh/conventions/me-sh-conventions.yml
  title: ''
  type: Conventions
  url: conventions/me-sh-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://me.sh/security
- group: auth
  href: https://artifacts.apis.io/me-sh/scopes/me-sh-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/me-sh-scopes.yml
- group: operate
  href: https://artifacts.apis.io/me-sh/lifecycle/me-sh-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/me-sh-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/me-sh/lifecycle/me-sh-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/me-sh-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/me-sh/conformance/me-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/me-sh-conformance.yml
- group: other
  href: https://artifacts.apis.io/me-sh/overlays/me-sh-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/me-sh-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/me-sh/llms/me-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/me-sh-llms.txt
- group: build
  href: https://artifacts.apis.io/me-sh/mcp/me-sh-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/me-sh-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/me-sh/mcp/me-sh-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/me-sh-mcp.yml
- group: agent
  href: https://artifacts.apis.io/me-sh/well-known/me-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/me-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/me-sh/hosts/me-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/me-sh-hosts.yml
- group: build
  href: https://artifacts.apis.io/me-sh/integrations/me-sh-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/me-sh-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/me-sh/vendors/me-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/me-sh-vendors.yml
- group: auth
  href: https://artifacts.apis.io/me-sh/authentication/me-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/me-sh-authentication.yml
- group: auth
  href: https://artifacts.apis.io/me-sh/security/me-sh-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/me-sh-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/me-sh/security/me-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/me-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/me-sh/security/me-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/me-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://me.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://api.docs.me.sh/
- group: docs
  title: ''
  type: APIReference
  url: https://api.docs.me.sh/
- group: operate
  title: ''
  type: HelpCenter
  url: https://library.me.sh/
- group: operate
  title: ''
  type: Support
  url: https://me.sh/contact
- group: operate
  title: ''
  type: ChangeLog
  url: https://library.me.sh/whats-new/
- group: commercial
  title: ''
  type: Pricing
  url: https://me.sh/pricing
- group: auth
  title: ''
  type: Security
  url: https://me.sh/security
- group: commercial
  title: ''
  type: TermsOfService
  url: https://library.me.sh/knowledge-base/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://library.me.sh/knowledge-base/security-and-privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://me.sh/press/kit
- group: build
  title: ''
  type: Integrations
  url: https://me.sh/integrations
- group: other
  title: ''
  type: Feedback
  url: https://feedback.me.sh/
- group: other
  title: ''
  type: RSSFeed
  url: https://me.sh/rss.xml
- group: company
  title: ''
  type: About
  url: https://me.sh/about
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/MeshHQ
- group: other
  title: ''
  type: X
  url: https://x.com/MeshHQ
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@getmeshapp
created: '2026-12-09'
description: Mesh (previously named Clay) is a rolodex and personal CRM for iPhone, Mac, Windows and the web that is built automatically from your email, calendar and social accounts to help people manage their personal and professional relationships. It offers search, notes, reminders, groups and integrations, and publishes a private-beta Mesh API (api.me.sh) for searching and working with contacts using an API key. Mesh is backed by investors including General Catalyst and is part of Automattic.
image: https://me.sh/apple-touch-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.me.sh over streamable HTTP requiring OAuth; 18 tools listed.
  name: Mesh MCP Server
  slug: mesh
modified: '2026-12-09'
name: Mesh
nav: Providers
network: true
overview: 'Mesh publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Activity API, Contacts API, Enrichment API, and 5 more. Tagged areas include Company, CRM, Personal CRM, Contacts, and Relationship Management.


  The Mesh catalog on APIs.io includes 1 Spectral governance ruleset.


  Mesh''s developer surface includes changelog, authentication, documentation, API reference, support, pricing, YouTube channel, and 34 more developer resources.'
plans:
- name: Mesh Plans Pricing
  plan_count: 4
  slug: me-sh-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 0
  name: Mesh Rate Limits
  slug: me-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Mesh API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: me-sh-rules
scopes:
- name: Mesh Scopes
  scope_count: 2
  slug: me-sh-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 53.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.54
      facet: regulatory
      mean: 15.1
      score: 45.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.72
  coverage:
    artifact_dirs: 23
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 58.5
    developer_ergonomics: 32.6
    discoverability: 76.7
    operational_transparency: 31.0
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
      marker_coverage: 100.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mesh Authentication
  slug: me-sh-authentication
  summary_line: http/apiKey · 2 schemes
- kind: domain-security
  name: Mesh Domain Security
  slug: me-sh-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Mesh Vulnerability Disclosure
  slug: me-sh-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Mesh Trust Center
  slug: me-sh-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: me-sh
tags:
- Company
- CRM
- Personal CRM
- Contacts
- Relationship Management
- Productivity
- Networking
website: https://me.sh/
---
