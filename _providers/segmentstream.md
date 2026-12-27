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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted Model Context Protocol server exposing SegmentStream's marketing measurement, attribution, budget-optimization, and BigQuery query capabilities as agent-callable tools (read-only reporting by d
  name: SegmentStream MCP
  slug: segmentstream-mcp
artifact_total: 13
common:
- group: company
  title: ''
  type: Website
  url: https://segmentstream.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.segmentstream.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.segmentstream.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.segmentstream.com/mcp/getting-started
- group: company
  title: ''
  type: Blog
  url: https://segmentstream.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://segmentstream.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.segmentstream.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://segmentstream.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://segmentstream.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/segmentstream
- group: operate
  title: ''
  type: StatusPage
  url: https://status.segmentstream.com
- group: agent
  href: https://artifacts.apis.io/segmentstream/mcp/segmentstream-mcp.yml
  title: SegmentStream MCP server
  type: MCPServer
  url: mcp/segmentstream-mcp.yml
- group: agent
  href: https://artifacts.apis.io/segmentstream/well-known/segmentstream-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/segmentstream-well-known.yml
- group: agent
  href: https://artifacts.apis.io/segmentstream/llms/segmentstream-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/segmentstream-llms.txt
- group: build
  href: https://artifacts.apis.io/segmentstream/packages/segmentstream-packages.yml
  title: ''
  type: Packages
  url: packages/segmentstream-packages.yml
- group: build
  href: https://artifacts.apis.io/segmentstream/packages/segmentstream-packages.yml
  title: ''
  type: SDKs
  url: packages/segmentstream-packages.yml
- group: auth
  href: https://artifacts.apis.io/segmentstream/authentication/segmentstream-authentication.yml
  title: ''
  type: Authentication
  url: authentication/segmentstream-authentication.yml
- group: design
  href: https://artifacts.apis.io/segmentstream/conventions/segmentstream-conventions.yml
  title: ''
  type: Conventions
  url: conventions/segmentstream-conventions.yml
- group: design
  href: https://artifacts.apis.io/segmentstream/conformance/segmentstream-conformance.yml
  title: ''
  type: Conformance
  url: conformance/segmentstream-conformance.yml
- group: design
  href: https://artifacts.apis.io/segmentstream/lifecycle/segmentstream-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/segmentstream-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/segmentstream/security/segmentstream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/segmentstream-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/segmentstream/security/segmentstream-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/segmentstream-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://segmentstream.com/trust
- group: agent
  href: https://artifacts.apis.io/segmentstream/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/segmentstream/a2a/segmentstream-a2a.yml
  title: SegmentStream A2A agent card
  type: AgentCard
  url: a2a/segmentstream-a2a.yml
- group: build
  href: https://artifacts.apis.io/segmentstream/cli/segmentstream-cli.yml
  title: SegmentStream CLI
  type: CLI
  url: cli/segmentstream-cli.yml
- group: operate
  href: https://artifacts.apis.io/segmentstream/changelog/segmentstream-changelog.yml
  title: SegmentStream product updates
  type: ChangeLog
  url: changelog/segmentstream-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/segmentstream/plans/segmentstream-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/segmentstream-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/segmentstream/rate-limits/segmentstream-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/segmentstream-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/segmentstream/errors/segmentstream-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/segmentstream-error-codes.yml
- group: design
  href: https://artifacts.apis.io/segmentstream/components/segmentstream-components.yml
  title: SegmentStream SDK and embedded components
  type: Components
  url: components/segmentstream-components.yml
- group: commercial
  href: https://artifacts.apis.io/segmentstream/terms/segmentstream-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/segmentstream-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/segmentstream/privacy/segmentstream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/segmentstream-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/segmentstream/compliance/segmentstream-compliance.yml
  title: ''
  type: Attestations
  url: compliance/segmentstream-compliance.yml
- group: other
  href: https://artifacts.apis.io/segmentstream/eligibility/segmentstream-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/segmentstream-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/segmentstream/data-license/segmentstream-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/segmentstream-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/segmentstream/axprobe
created: '2026-07-17'
description: SegmentStream is a marketing measurement platform that gives AI agents an attribution, budget-optimization, and incrementality-testing "brain." It consolidates first-party and third-party marketing data in Google BigQuery and applies ML-powered, cross-channel attribution across 20+ ad platforms (Google Ads, Meta, TikTok, LinkedIn, Microsoft, Snapchat, Pinterest, Reddit, Criteo, and more), then recommends budget reallocation via marginal-ROAS analysis and validates impact with geo-holdout incrementality experiments. Every capability is exposed as a tool through a hosted Model Context Protocol (MCP) server, so Claude, ChatGPT, Cursor, and any MCP client can query attribution reports, manage configuration, and run BigQuery SQL over a workspace. Backed by Techstars.
finops:
- has_sources: true
  method: derived
  name: SegmentStream Finops
  primary_unit: subscription
  service_category: ''
  slug: segmentstream-finops
  template: false
image: https://segmentstream.com/images/og-image.png
layout: provider
mcp_servers:
- description: 'Hosted remote MCP server that gives AI tools secure, read-only access to a SegmentStream workspace via the Model Context Protocol. Exposes marketing measurement, attribution, budget optimization, and '
  name: SegmentStream MCP Server
  slug: segmentstream
modified: '2026-08-13'
name: SegmentStream
nav: Providers
network: true
overview: 'SegmentStream is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing Analytics, Attribution, Marketing Measurement, and Advertising.


  SegmentStream''s developer surface includes documentation, getting-started guide, engineering blog, pricing, signup flow, authentication, CLI, and 30 more developer resources.'
plans:
- name: SegmentStream Plans Pricing
  plan_count: 3
  slug: segmentstream-plans-pricing
- name: SegmentStream Price Estimates
  plan_count: 0
  slug: segmentstream-price-estimates
random_paper: 7
rate_limits:
- limit_count: 0
  name: SegmentStream Rate Limits
  slug: segmentstream-rate-limits
score:
  band: developing
  composite: 39.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 37.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.37
  coverage:
    artifact_dirs: 31
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 87.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 39.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/segmentstream/segmentstream-2026-08-17T081754.png
security:
- kind: authentication
  name: SegmentStream Authentication
  slug: segmentstream-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: SegmentStream Domain Security
  slug: segmentstream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: SegmentStream Trust Center
  slug: segmentstream-trust-center
  summary_line: SOC 2, GDPR
skill_count: 4
skills:
- name: Configure conversions and query performance
  slug: segmentstream-configure-conversions
  url: https://artifacts.apis.io/segmentstream/skills/segmentstream-configure-conversions.md
- name: Measure attribution and optimize ad spend
  slug: segmentstream-measure-and-optimize-spend
  url: https://artifacts.apis.io/segmentstream/skills/segmentstream-measure-and-optimize-spend.md
- name: Segmentstream
  slug: segmentstream-provider-skill
  url: https://artifacts.apis.io/segmentstream/skills/segmentstream-provider-skill.md
- name: Read geo-incrementality experiment results
  slug: segmentstream-run-geo-incrementality-test
  url: https://artifacts.apis.io/segmentstream/skills/segmentstream-run-geo-incrementality-test.md
slug: segmentstream
tags:
- Company
- Marketing Analytics
- Attribution
- Marketing Measurement
- Advertising
- Budget Optimization
- Incrementality
- BigQuery
- MCP
- AI Agents
- A2A
website: https://segmentstream.com/
---
