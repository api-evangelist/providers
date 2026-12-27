---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: full
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) that connects Claude, ChatGPT and other MCP-compatible assistants to a family's own Cleo account to manage tasks, meals, recipes, groceries, trips, baby tracking an
  name: Cleo Connector (MCP)
  slug: cleo-connector
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/cleofamily-app/integrations/cleofamily-app-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cleofamily-app-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/cleofamily-app/plans/cleofamily-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cleofamily-app-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/cleofamily-app/cli/cleofamily-app-cli.yml
  title: ''
  type: CLI
  url: cli/cleofamily-app-cli.yml
- group: operate
  href: https://artifacts.apis.io/cleofamily-app/changelog/cleofamily-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/cleofamily-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/cleofamily-app/conventions/cleofamily-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cleofamily-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cleofamily-app/authentication/cleofamily-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cleofamily-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/cleofamily-app/lifecycle/cleofamily-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cleofamily-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cleofamily-app/errors/cleofamily-app-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/cleofamily-app-error-codes.yml
- group: design
  href: https://artifacts.apis.io/cleofamily-app/conformance/cleofamily-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cleofamily-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cleofamily-app/mcp/cleofamily-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cleofamily-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cleofamily-app/well-known/cleofamily-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cleofamily-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/cleofamily-app/hosts/cleofamily-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cleofamily-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/cleofamily-app/vendors/cleofamily-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cleofamily-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/cleofamily-app/packages/cleofamily-app-packages.yml
  title: ''
  type: SDKs
  url: packages/cleofamily-app-packages.yml
- group: build
  href: https://artifacts.apis.io/cleofamily-app/packages/cleofamily-app-packages.yml
  title: ''
  type: Packages
  url: packages/cleofamily-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/cleofamily-app/security/cleofamily-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cleofamily-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cleofamily.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cleofamily.app/assistant/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.cleofamily.app/releases
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cleofamily.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://track.cleofamily.app/sign-up
- group: operate
  title: ''
  type: Support
  url: https://www.cleofamily.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cleofamily.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cleofamily.app/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/cleo-family-apps/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/cleofamilyapps/
- group: commercial
  href: https://artifacts.apis.io/cleofamily-app/terms/cleofamily-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cleofamily-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cleofamily-app/privacy/cleofamily-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cleofamily-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cleofamily-app/eligibility/cleofamily-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cleofamily-app-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cleofamily-app/ai-preferences/cleofamily-app-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cleofamily-app-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cleofamily-app/data-license/cleofamily-app-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cleofamily-app-data-license.yml
created: '2026-11-04'
description: 'Cleo (cleofamily.app) is a family of apps for parents built by sole developer Scott Wittrock: Cleo Track (logging feedings, diaper changes, sleep and medicines on web and iOS), Cleo Routine (a visual routine builder for children on iOS), Cleo Plan (family meal, grocery and task planning on the web), and Cleo Assistant, a connector described in its terms as an API and MCP server that brings a family''s own Cleo data into AI tools such as Claude, ChatGPT and Cursor. Cleo keeps one shared family context across agents, apps and text messaging, and each connected agent sees only what the family chooses to share.'
image: https://cleofamily.app/opengraph-image?ccc496c5678ffe70
layout: provider
mcp_servers:
- description: Cleo's official hosted MCP server (the 'Cleo connector'), documented at cleofamily.app/assistant/docs. It connects Claude, ChatGPT and other remote-MCP clients over Streamable HTTP to a family's own C
  name: Cleo Connector (MCP)
  slug: cleo-connector-mcp
modified: '2026-11-04'
name: Cleo
nav: Providers
network: true
overview: 'Cleo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Family, Parenting, Baby Tracking, and Meal Planning.


  Cleo''s developer surface includes CLI, changelog, authentication, documentation, pricing, signup flow, support, and 24 more developer resources.'
plans:
- name: Cleo Plans Pricing
  plan_count: 3
  slug: cleofamily-app-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Cleo Rate Limits
  slug: cleofamily-app-rate-limits
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 17.9
      score: 18.7
      weight: 0.15
    base: 34.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.69
  coverage:
    artifact_dirs: 23
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cleo Authentication
  slug: cleofamily-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cleo Domain Security
  slug: cleofamily-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cleofamily-app
tags:
- Company
- Family
- Parenting
- Baby Tracking
- Meal Planning
- MCP
- AI Assistant
- Productivity
website: https://cleofamily.app/
---
