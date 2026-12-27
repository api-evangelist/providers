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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 45.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read (and timeline-write) access to Crossbeam Ecosystem Intelligence — partners, populations, reports/overlaps, and real-time signals — via a versioned REST API secured with OAuth 2.0. Requires an Aut
  name: Crossbeam Partner API
  slug: crossbeam-partner-api
artifact_total: 15
asyncapis:
- description: ''
  name: Crossbeam Signals Webhooks
  slug: crossbeam-signals-webhooks
collections:
- collection_type: postman
  name: Crossbeam Partner API
  slug: postman-crossbeam-partner-api
common:
- group: auth
  href: https://artifacts.apis.io/crossbeam/security/crossbeam-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crossbeam-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/crossbeam/security/crossbeam-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crossbeam-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.crossbeam.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.crossbeam.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.crossbeam.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.crossbeam.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.crossbeam.com/en/articles/4677142-rest-api
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.crossbeam.com/en/
- group: operate
  title: ''
  type: Support
  url: https://help.crossbeam.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.crossbeam.com/resources/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.crossbeam.com/resources/product-updates
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getcrossbeam
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crossbeam.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.crossbeam.com/register
- group: start
  title: ''
  type: Login
  url: https://app.crossbeam.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crossbeam.com/legal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crossbeam.com/legal/crossbeam-privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crossbeam.com/
- group: auth
  href: https://artifacts.apis.io/crossbeam/authentication/crossbeam-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crossbeam-authentication.yml
- group: auth
  href: https://artifacts.apis.io/crossbeam/scopes/crossbeam-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/crossbeam-scopes.yml
- group: design
  href: https://artifacts.apis.io/crossbeam/conventions/crossbeam-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crossbeam-conventions.yml
- group: design
  href: https://artifacts.apis.io/crossbeam/asyncapi/crossbeam-signals-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/crossbeam-signals-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/crossbeam/mcp/crossbeam-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crossbeam-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crossbeam/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/crossbeam/llms/crossbeam-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crossbeam-llms.txt
- group: design
  href: https://artifacts.apis.io/crossbeam/conformance/crossbeam-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crossbeam-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.crossbeam.com/
- group: design
  href: https://artifacts.apis.io/crossbeam/data-model/crossbeam-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crossbeam-data-model.yml
- group: design
  href: https://artifacts.apis.io/crossbeam/lifecycle/crossbeam-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crossbeam-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/crossbeam/changelog/crossbeam-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crossbeam-changelog.yml
- group: build
  href: https://artifacts.apis.io/crossbeam/mcp/crossbeam-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/crossbeam-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/crossbeam/well-known/crossbeam-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crossbeam-well-known.yml
- group: build
  href: https://artifacts.apis.io/crossbeam/packages/crossbeam-packages.yml
  title: ''
  type: Packages
  url: packages/crossbeam-packages.yml
- group: build
  href: https://artifacts.apis.io/crossbeam/packages/crossbeam-packages.yml
  title: ''
  type: SDKs
  url: packages/crossbeam-packages.yml
- group: commercial
  href: https://artifacts.apis.io/crossbeam/plans/crossbeam-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crossbeam-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/crossbeam/rate-limits/crossbeam-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crossbeam-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/crossbeam/errors/crossbeam-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crossbeam-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/crossbeam/security/crossbeam-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/crossbeam-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.crossbeam.com/legal/responsible-disclosure
- group: build
  title: ''
  type: Postman
  url: https://developers.crossbeam.com/
- group: other
  href: https://artifacts.apis.io/crossbeam/privacy/crossbeam-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crossbeam-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getcrossbeam/crossbeam-claude-skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/getcrossbeam/crossbeam-plugin
created: '2026-07-17'
description: 'Crossbeam is the leading Ecosystem-Led Growth (ELG) platform: a secure data-collaboration network that lets companies compare CRM data with their partners to uncover shared customers, overlapping prospects, and co-selling opportunities without exposing sensitive records. It turns partner-sourced overlaps, populations, and real-time signals into "Ecosystem Intelligence" that flows into GTM tools and AI agents. Crossbeam exposes this data through a REST Partner API (OAuth 2.0), real-time Signals webhooks, a remote MCP server, and in-app AI Chat, backed by SOC 2 Type II, GDPR, CCPA, and PCI DSS compliance.'
finops:
- has_sources: true
  method: derived
  name: Crossbeam Finops
  primary_unit: platform fee
  service_category: ''
  slug: crossbeam-finops
  template: false
image: https://cdn.prod.website-files.com/66955639e4d4a6eebd7168b9/67659cb901d6d8f4eb2bd567_crossbeam_opengraph.avif
layout: provider
mcp_servers:
- description: Remote MCP server over HTTP; 9 tools listed.
  name: Crossbeam MCP Server
  slug: crossbeam
modified: '2026-08-14'
name: Crossbeam
nav: Providers
network: true
overview: 'Crossbeam is listed with 1 API on the [APIs.io](https://apis.io/) network: Partner API. Tagged areas include Company, Ecosystem-Led Growth, Partnerships, Account Mapping, and Co-Selling.


  The Crossbeam catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Crossbeam''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, changelog, pricing, and 36 more developer resources.'
plans:
- name: Crossbeam Plans Pricing
  plan_count: 8
  slug: crossbeam-plans-pricing
- name: Crossbeam Price Estimates
  plan_count: 0
  slug: crossbeam-price-estimates
random_paper: 39
rate_limits:
- limit_count: 0
  name: Crossbeam Rate Limits
  slug: crossbeam-rate-limits
scopes:
- name: Crossbeam Scopes
  scope_count: 6
  slug: crossbeam-scopes
  summary_line: 6 scopes
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.95
      facet: regulatory
      mean: 15.1
      score: 48.1
      weight: 0.15
    base: 55.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.33
  coverage:
    artifact_dirs: 28
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 74.4
    discoverability: 71.7
    operational_transparency: 50.0
  previous_composite: 60.3
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 48.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/crossbeam/crossbeam-2026-07-25T210753.png
security:
- kind: authentication
  name: Crossbeam Authentication
  slug: crossbeam-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Crossbeam Domain Security
  slug: crossbeam-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Crossbeam Vulnerability Disclosure
  slug: crossbeam-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Crossbeam Trust Center
  slug: crossbeam-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 2
skills:
- name: crossbeam-api-guide
  slug: crossbeam-api-guide
  url: https://artifacts.apis.io/crossbeam/skills/crossbeam-api-guide.md
- name: crossbeam-partner-overlap-sync
  slug: crossbeam-partner-overlap-sync
  url: https://artifacts.apis.io/crossbeam/skills/crossbeam-partner-overlap-sync.md
slug: crossbeam
tags:
- Company
- Ecosystem-Led Growth
- Partnerships
- Account Mapping
- Co-Selling
- Data Collaboration
- Sales Intelligence
- CRM
- Webhook
- MCP
website: http://www.crossbeam.com/
---
