---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: documented
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 49.3
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 91
  human_in_the_loop: 7
  name: ZippyKid Agentic Access
  operation_count: 149
  slug: zippykid-agentic-access
  summary_line: 149 operations · 91 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://my.pressable.com/v1
  baseurl_source: declared
  description: The account API from ZippyKid — 4 operation(s) for account.
  name: ZippyKid Account API
  slug: zippykid-account-api
- baseURL: https://my.pressable.com/v1
  baseurl_source: declared
  description: The activity API from ZippyKid — 2 operation(s) for activity.
  name: ZippyKid Activity API
  slug: zippykid-activity-api
- baseURL: https://my.pressable.com/v1
  baseurl_source: declared
  description: The auth API from ZippyKid — 2 operation(s) for auth.
  name: ZippyKid Auth API
  slug: zippykid-auth-api
- baseURL: https://my.pressable.com/v1
  baseurl_source: declared
  description: The collaborators API from ZippyKid — 8 operation(s) for collaborators.
  name: ZippyKid Collaborators API
  slug: zippykid-collaborators-api
- baseURL: https://my.pressable.com/v1
  baseurl_source: declared
  description: 'The http: API from ZippyKid — 1 operation(s) for http:.'
  name: 'ZippyKid http: API'
  slug: zippykid-http-api
- baseURL: https://my.pressable.com/v1
  baseurl_source: declared
  description: The mu-plugins API from ZippyKid — 2 operation(s) for mu-plugins.
  name: ZippyKid Mu Plugins API
  slug: zippykid-mu-plugins-api
- baseURL: https://my.pressable.com/v1
  baseurl_source: declared
  description: The sites API from ZippyKid — 88 operation(s) for sites.
  name: ZippyKid Sites API
  slug: zippykid-sites-api
- baseURL: https://my.pressable.com/v1
  baseurl_source: declared
  description: The zones API from ZippyKid — 5 operation(s) for zones.
  name: ZippyKid Zones API
  slug: zippykid-zones-api
artifact_total: 28
asyncapis:
- description: ''
  name: Zippykid Webhooks
  slug: zippykid-webhooks
collections:
- collection_type: open
  name: Pressable API Documentation (v1) account API
  slug: open-zippykid-account-api
- collection_type: open
  name: Pressable API Documentation (v1) account activity API
  slug: open-zippykid-activity-api
- collection_type: open
  name: Pressable API Documentation (v1) account auth API
  slug: open-zippykid-auth-api
- collection_type: open
  name: Pressable API Documentation (v1) account collaborators API
  slug: open-zippykid-collaborators-api
- collection_type: open
  name: 'Pressable API Documentation (v1) account http: API'
  slug: open-zippykid-http-api
- collection_type: open
  name: Pressable API Documentation (v1) account mu-plugins API
  slug: open-zippykid-mu-plugins-api
- collection_type: open
  name: Pressable API Documentation (v1) account sites API
  slug: open-zippykid-sites-api
- collection_type: open
  name: Pressable API Documentation (v1) account zones API
  slug: open-zippykid-zones-api
common:
- group: commercial
  href: https://artifacts.apis.io/zippykid/plans/zippykid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zippykid-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/zippykid/capabilities/zippykid-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/zippykid-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://pressable.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://my.pressable.com/documentation/api/v1
- group: docs
  title: ''
  type: Documentation
  url: https://my.pressable.com/documentation/api/v1
- group: docs
  title: ''
  type: APIReference
  url: https://my.pressable.com/documentation/api/v1
- group: start
  title: ''
  type: GettingStarted
  url: https://my.pressable.com/documentation/api/v1/introduction.md
- group: operate
  title: ''
  type: Support
  url: https://pressable.com/knowledgebase/
- group: company
  title: ''
  type: Blog
  url: https://pressable.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://pressable.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://my.pressable.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pressable.com/legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pressable.com/legal/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://pressable.com/changelog/
- group: operate
  title: ''
  type: StatusPage
  url: https://pressablestatus.com/
- group: docs
  href: https://artifacts.apis.io/zippykid/openapi/_original/zippykid-pressable-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/zippykid-pressable-openapi-original.json
- group: other
  href: https://artifacts.apis.io/zippykid/overlays/zippykid-pressable-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zippykid-pressable-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/zippykid/llms/zippykid-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zippykid-llms.txt
- group: agent
  href: https://artifacts.apis.io/zippykid/mcp/zippykid-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zippykid-mcp.yml
- group: auth
  href: https://artifacts.apis.io/zippykid/authentication/zippykid-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zippykid-authentication.yml
- group: auth
  href: https://artifacts.apis.io/zippykid/scopes/zippykid-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/zippykid-scopes.yml
- group: design
  href: https://artifacts.apis.io/zippykid/conventions/zippykid-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zippykid-conventions.yml
- group: design
  href: https://artifacts.apis.io/zippykid/errors/zippykid-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zippykid-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zippykid/lifecycle/zippykid-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zippykid-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/zippykid/changelog/zippykid-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/zippykid-changelog.yml
- group: design
  href: https://artifacts.apis.io/zippykid/asyncapi/zippykid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zippykid-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zippykid/conformance/zippykid-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zippykid-conformance.yml
- group: design
  href: https://artifacts.apis.io/zippykid/data-model/zippykid-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zippykid-data-model.yml
- group: agent
  href: https://artifacts.apis.io/zippykid/well-known/zippykid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zippykid-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zippykid/security/zippykid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zippykid-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zippykid/agentic-access/zippykid-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zippykid-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/zippykid/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: ZippyKid is the company behind Pressable, a managed WordPress hosting platform now operated as an Automattic brand and built on Automattic's WP Cloud infrastructure. Surfaced as a 500 Global portfolio company and added to the API Evangelist network, Pressable delivers managed WordPress hosting with autoscaling, a global CDN, Jetpack Security, daily backups, and SSH/Git/WP-CLI access. For developers and agencies it exposes a full OAuth 2.0 REST API (v1) covering sites, domains, DNS zones, Git deploys, plugins, themes, edge cache and collaborators; 66 webhook events; and a published remote MCP server (75+ tools) for AI-driven site management from Claude, Gemini CLI and ChatGPT.
finops:
- has_sources: true
  method: derived
  name: ZippyKid Finops
  primary_unit: subscription
  service_category: ''
  slug: zippykid-finops
  template: false
image: https://i0.wp.com/pressable.com/wp-content/uploads/2024/07/dk-pressable-hosting.png
layout: provider
mcp_servers:
- description: Remote MCP server at pressable.com over HTTP.
  name: ZippyKid MCP Server
  slug: pressable
modified: '2026-07-21'
name: ZippyKid
nav: Providers
network: true
overview: 'ZippyKid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Activity API, Auth API, and 5 more. Tagged areas include Company, WordPress, Managed Hosting, WordPress Hosting, and Web Hosting.


  The ZippyKid catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ZippyKid''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 25 more developer resources.'
plans:
- name: ZippyKid Plans Pricing
  plan_count: 9
  slug: zippykid-plans-pricing
- name: ZippyKid Price Estimates
  plan_count: 0
  slug: zippykid-price-estimates
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: ZippyKid API Rules
  rule_count: 47
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 7
  slug: zippykid-rules
scopes:
- name: ZippyKid Scopes
  scope_count: 13
  slug: zippykid-scopes
  summary_line: 13 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 55.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 53.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.13
  coverage:
    artifact_dirs: 33
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 60.3
    developer_ergonomics: 58.9
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 55.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/zippykid/zippykid-2026-08-17T083111.png
security:
- kind: authentication
  name: ZippyKid Authentication
  slug: zippykid-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: ZippyKid Domain Security
  slug: zippykid-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Connect a repo and deploy to a Pressable site
  slug: zippykid-git-deploy
- name: Provision a Pressable WordPress site
  slug: zippykid-provision-site
slug: zippykid
tags:
- Company
- WordPress
- Managed Hosting
- WordPress Hosting
- Web Hosting
- WP Cloud
- MCP
- DevOps
website: https://pressable.com
---
