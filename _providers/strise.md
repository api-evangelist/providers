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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for programmatic access to core Strise functionality — search companies and persons, screen for PEP/sanctions/ownership, run reviews, manage a monitoring portfolio, and subscribe to webhoo
  name: Strise Connect API
  slug: strise-connect-api
artifact_total: 10
asyncapis:
- description: ''
  name: Strise Webhooks
  slug: strise-webhooks
common:
- group: company
  title: ''
  type: Website
  url: https://www.strise.ai
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.strise.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.strise.ai
- group: docs
  title: ''
  type: APIReference
  url: https://graphql.strise.ai/connect/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.strise.ai/api/onboarding-a-business-customer/
- group: operate
  title: ''
  type: Support
  url: https://docs.strise.ai/help-center/
- group: company
  title: ''
  type: Blog
  url: https://www.strise.ai/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/strise
- group: start
  title: ''
  type: SignUp
  url: https://app.strise.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.strise.ai/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.strise.ai/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.strise.ai/
- group: auth
  title: ''
  type: Compliance
  url: https://docs.strise.ai/technology/compliance-in-strise/
- group: auth
  title: ''
  type: Security
  url: https://docs.strise.ai/technology/bug-bounty-program/
- group: agent
  href: https://artifacts.apis.io/strise/mcp/strise-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/strise-mcp.yml
- group: agent
  href: https://artifacts.apis.io/strise/llms/strise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strise-llms.txt
- group: agent
  href: https://artifacts.apis.io/strise/well-known/strise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/strise-well-known.yml
- group: auth
  href: https://artifacts.apis.io/strise/authentication/strise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/strise-authentication.yml
- group: design
  href: https://artifacts.apis.io/strise/conventions/strise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/strise-conventions.yml
- group: design
  href: https://artifacts.apis.io/strise/conformance/strise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/strise-conformance.yml
- group: start
  href: https://artifacts.apis.io/strise/sandbox/strise-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/strise-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/strise/changelog/strise-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/strise-changelog.yml
- group: design
  href: https://artifacts.apis.io/strise/asyncapi/strise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/strise-webhooks.yml
- group: design
  href: https://artifacts.apis.io/strise/lifecycle/strise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/strise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/strise/data-model/strise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/strise-data-model.yml
- group: auth
  href: https://artifacts.apis.io/strise/security/strise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/strise/security/strise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/strise-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/strise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/strise/privacy/strise-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/strise-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/strise/compliance/strise-compliance.yml
  title: ''
  type: Attestations
  url: compliance/strise-compliance.yml
created: '2026-07-17'
description: Strise is an Oslo-based (founded 2019) AI platform for financial-crime compliance — "The Autonomous FinCrime Department" that European fincrime teams run on. It automates AML and KYC/KYB work across a Knowledge Graph of companies, persons, ownership, PEP/sanctions and adverse-media screening, continuous monitoring, identity verification and risk scoring. Beyond the SaaS modules (SuperData, RiskLense, Compliance Memory, KYB, KYC, Monitoring, IDV, Forms, Grow), Strise exposes its platform programmatically through the Strise Connect API — a GraphQL API for search, screening, portfolio monitoring, reviews and webhooks — and a hosted, OAuth-protected MCP server for AI agents.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/strise.png
layout: provider
mcp_servers:
- description: Official hosted, remote MCP server that exposes a curated subset of the Strise Connect (GraphQL) platform to Claude and other MCP-aware assistants. Built on Connect. Destructive tools are flagged dest
  name: Strise MCP Server
  slug: strise
modified: '2026-07-21'
name: Strise
nav: Providers
network: true
overview: 'Strise is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, RegTech, AML, and KYC.


  The Strise catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Strise''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 23 more developer resources.'
random_paper: 26
score:
  band: developing
  composite: 48.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.68
      facet: regulatory
      mean: 15.1
      score: 33.0
      weight: 0.15
    base: 45.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.01
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 64.5
    discoverability: 75.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - norway
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 48.0
  provenance:
    conformance: first-party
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
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/strise/strise-2026-08-17T082140.png
security:
- kind: authentication
  name: Strise Authentication
  slug: strise-authentication
  summary_line: http/oauth2/openIdConnect · 3 schemes
- kind: domain-security
  name: Strise Domain Security
  slug: strise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Strise Vulnerability Disclosure
  slug: strise-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Strise Trust Center
  slug: strise-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
skill_count: 3
skills:
- name: Consume monitoring alerts over the Connect API
  slug: strise-consume-monitoring-alerts
  url: https://artifacts.apis.io/strise/skills/strise-consume-monitoring-alerts.md
- name: Onboard a business customer with Strise
  slug: strise-onboard-business-customer
  url: https://artifacts.apis.io/strise/skills/strise-onboard-business-customer.md
- name: Run a review and fetch its PDF report
  slug: strise-run-review-and-fetch-report
  url: https://artifacts.apis.io/strise/skills/strise-run-review-and-fetch-report.md
slug: strise
tags:
- Company
- Fintech
- RegTech
- AML
- KYC
- KYB
- Compliance
- Financial Crime
- Screening
- Sanctions
- PEP
- GraphQL
- MCP
website: https://www.strise.ai
---
