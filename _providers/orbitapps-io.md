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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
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
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 63
  human_in_the_loop: 4
  name: Orbit Agentic Access
  operation_count: 133
  slug: orbitapps-io-agentic-access
  summary_line: 133 operations · 63 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: A deployed app's own data — read its tables and rows through the app's admin panel
  name: Orbit Admin API
  slug: orbitapps-io-admin-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Agent + integration members — create, list, revoke; mint org-scoped tokens
  name: Orbit Agents API
  slug: orbitapps-io-agents-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: App endpoints — projects within an org
  name: Orbit Apps API
  slug: orbitapps-io-apps-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Uploaded files — a design's own assets (logo, hero photo) and files an agent reads
  name: Orbit Artifacts API
  slug: orbitapps-io-artifacts-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Org billing reads — wallet, usage, ledger
  name: Orbit Billing API
  slug: orbitapps-io-billing-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Block vocabulary — composable UI + workflow units to discover and configure
  name: Orbit Blocks API
  slug: orbitapps-io-blocks-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Exploration boards — an app's cycles, and the board tools an agent draws with
  name: Orbit Boards API
  slug: orbitapps-io-boards-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: App deployment status — list and inspect deployments per app
  name: Orbit Deployments API
  slug: orbitapps-io-deployments-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: RFC 8628 device-authorization flow — how CLIs mint their first token
  name: Orbit Device API
  slug: orbitapps-io-device-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Workflow runs — trigger pre-deploy executions and observe them as async jobs
  name: Orbit Executions API
  slug: orbitapps-io-executions-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Health check endpoints
  name: Orbit Health API
  slug: orbitapps-io-health-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: App starting points available to an organization
  name: Orbit Ideas API
  slug: orbitapps-io-ideas-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Stock-photo catalog — hotlinkable, attributed photography for authored apps
  name: Orbit Images API
  slug: orbitapps-io-images-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Caller identity endpoints
  name: Orbit Me API
  slug: orbitapps-io-me-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Org membership — list, invite, change roles, remove
  name: Orbit Members API
  slug: orbitapps-io-members-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Native builds and Google Play submission
  name: Orbit Mobile API
  slug: orbitapps-io-mobile-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: The OAuth API from Orbit — 1 operation(s) for oauth.
  name: Orbit OAuth API
  slug: orbitapps-io-oauth-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Organization endpoints
  name: Orbit Orgs API
  slug: orbitapps-io-orgs-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Render an app's live design-time state to a PNG screenshot
  name: Orbit Preview API
  slug: orbitapps-io-preview-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Recipe compositions — reusable sections and pages built from blocks
  name: Orbit Recipes API
  slug: orbitapps-io-recipes-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Talk to Orbit — the OpenAI Responses API over a person's conversation
  name: Orbit Responses API
  slug: orbitapps-io-responses-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Org secret store — encrypted credentials, write-only values
  name: Orbit Secrets API
  slug: orbitapps-io-secrets-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: The Skills API from Orbit — 1 operation(s) for skills.
  name: Orbit Skills API
  slug: orbitapps-io-skills-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: API token CRUD
  name: Orbit Tokens API
  slug: orbitapps-io-tokens-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: An app's languages — read what is translated and run the translator
  name: Orbit Translations API
  slug: orbitapps-io-translations-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Check an app's draft end to end on the org's agent sandbox — walks and runtime proofs, as async jobs
  name: Orbit Verifications API
  slug: orbitapps-io-verifications-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Event subscriptions — Orbit sends the organization's events to a URL, signed
  name: Orbit Webhooks API
  slug: orbitapps-io-webhooks-api
- baseURL: https://api.orbitapps.io
  baseurl_source: declared
  description: Mockup / workflow / entity workspaces — list per app, fetch the full node tree by id
  name: Orbit Workspaces API
  slug: orbitapps-io-workspaces-api
artifact_total: 34
common:
- group: other
  href: https://artifacts.apis.io/orbitapps-io/capabilities/orbitapps-io-capability-edges.yml
  title: Orbit Business Capability Map
  type: CapabilityMap
  url: capabilities/orbitapps-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/orbitapps-io/agentic-access/orbitapps-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orbitapps-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/orbitapps-io/plans/orbitapps-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orbitapps-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/orbitapps-io/rules/orbitapps-io-rules.yml
  title: ''
  type: Spectral
  url: rules/orbitapps-io-rules.yml
- group: design
  href: https://artifacts.apis.io/orbitapps-io/vocabulary/orbitapps-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orbitapps-io-vocabulary.yml
- group: build
  href: https://artifacts.apis.io/orbitapps-io/cli/orbitapps-io-cli.yml
  title: ''
  type: CLI
  url: cli/orbitapps-io-cli.yml
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/security/orbitapps-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/orbitapps-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/authentication/orbitapps-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orbitapps-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/orbitapps-io/errors/orbitapps-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orbitapps-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orbitapps-io/conformance/orbitapps-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orbitapps-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/orbitapps-io/llms/orbitapps-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orbitapps-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/well-known/orbitapps-io-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orbitapps-io-status-security.txt
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/well-known/orbitapps-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orbitapps-io-security.txt
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/well-known/orbitapps-io-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orbitapps-io-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/well-known/orbitapps-io-launch-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orbitapps-io-launch-security.txt
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/well-known/orbitapps-io-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orbitapps-io-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/well-known/orbitapps-io-cli-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orbitapps-io-cli-security.txt
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/well-known/orbitapps-io-bytes-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orbitapps-io-bytes-security.txt
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/well-known/orbitapps-io-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/orbitapps-io-api-security.txt
- group: agent
  href: https://artifacts.apis.io/orbitapps-io/well-known/orbitapps-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/orbitapps-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/orbitapps-io/hosts/orbitapps-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orbitapps-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/orbitapps-io/vendors/orbitapps-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orbitapps-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orbitapps.io/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orbitapps.io/
- group: operate
  title: ''
  type: Roadmap
  url: https://orbitapps.io/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orbitapps.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://orbitapps.io/pricing
- group: other
  title: ''
  type: Leadership
  url: https://orbitapps.io/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://orbitapps.io/changelog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.orbitapps.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.orbitapps.io</code
- group: docs
  title: ''
  type: APIReference
  url: https://docs.orbitapps.io/reference/apps
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/security/orbitapps-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/orbitapps-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/orbitapps-io/security/orbitapps-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orbitapps-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://orbitapps.io/
created: '2026-11-20'
description: Orbit builds and hosts web applications for users by allowing them to paste a website URL, Instagram, or a few lines of text. The platform creates a full‑stack app with its own database, custom domain, and hosting, offering the first app for free. It targets creators and small businesses seeking quick online presence without coding.
image: https://cdn.orbitapps.io/artifacts/82aeeeee-cdc2-45f1-b810-5e418a5ff461.jpg
layout: provider
modified: '2026-11-20'
name: Orbit
nav: Providers
network: true
overview: 'Orbit publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Admin API, Agents API, Apps API, and 25 more. Tagged areas include Web App, No-Code, Low-Code, Software-as-a-Service, and Creator Tools.


  The Orbit catalog on APIs.io includes 1 Spectral governance ruleset.


  Orbit''s developer surface includes CLI, authentication, pricing, changelog, documentation, API reference, and 29 more developer resources.'
plans:
- name: Orbit Plans Pricing
  plan_count: 5
  slug: orbitapps-io-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Orbit API Rules
  rule_count: 48
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 11
  slug: orbitapps-io-rules
score:
  band: strong
  composite: 58.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: 6.51
      facet: upsert
      mean: 7.06
      score: 72.2
      weight: 0.1
    base: 49.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.87
  coverage:
    artifact_dirs: 19
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 58.4
    developer_ergonomics: 41.9
    discoverability: 85.7
    operational_transparency: 42.9
  previous_composite: 58.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 72.2
security:
- kind: authentication
  name: Orbit Authentication
  slug: orbitapps-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Orbit Domain Security
  slug: orbitapps-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Orbit Vulnerability Disclosure
  slug: orbitapps-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: orbitapps-io
tags:
- Web App
- No-Code
- Low-Code
- Software-as-a-Service
- Creator Tools
website: https://orbitapps.io/
---
