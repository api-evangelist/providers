---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 50.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The AnnounceKit API provides GraphQL and REST endpoints for programmatically creating and updating posts, syncing user data, managing widgets, and automating product changelog workflows. Supports 11 w
  name: AnnounceKit API
  slug: announcekit-api
artifact_total: 15
asyncapis:
- description: ''
  name: Announcekit Webhooks
  slug: announcekit-webhooks
common:
- group: operate
  href: https://artifacts.apis.io/announcekit/rate-limits/announcekit-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/announcekit-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/announcekit/finops/announcekit-finops.yml
  title: ''
  type: FinOps
  url: finops/announcekit-finops.yml
- group: auth
  href: https://artifacts.apis.io/announcekit/security/announcekit-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/announcekit-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/announcekit/security/announcekit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/announcekit-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/announcekit
- group: company
  title: AnnounceKit Website
  type: Website
  url: https://announcekit.app/
- group: docs
  title: AnnounceKit Documentation
  type: Documentation
  url: https://announcekit.app/docs
- group: other
  title: AnnounceKit Features
  type: Features
  url: https://announcekit.app/features
- group: commercial
  title: AnnounceKit Pricing
  type: Pricing
  url: https://announcekit.app/pricing
- group: operate
  title: AnnounceKit Changelog
  type: ChangeLog
  url: https://changelog.announcekit.app/
- group: build
  title: AnnounceKit GitHub Organization
  type: GitHubOrganization
  url: https://github.com/announcekitapp
- group: other
  title: AnnounceKit Widgets
  type: Features
  url: https://announcekit.app/widgets
- group: build
  title: AnnounceKit Live Examples
  type: Examples
  url: https://announcekit.app/examples
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://announcekit.app/privacy-policy
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://announcekit.app/terms-of-service
- group: company
  title: ''
  type: Blog
  url: https://announcekit.app/blog/
- group: build
  href: https://artifacts.apis.io/announcekit/packages/announcekit-packages.yml
  title: AnnounceKit Client Libraries
  type: Packages
  url: packages/announcekit-packages.yml
- group: build
  href: https://artifacts.apis.io/announcekit/packages/announcekit-packages.yml
  title: AnnounceKit SDKs
  type: SDKs
  url: packages/announcekit-packages.yml
- group: agent
  href: https://artifacts.apis.io/announcekit/well-known/announcekit-well-known.yml
  title: AnnounceKit Well-Known Documents
  type: WellKnown
  url: well-known/announcekit-well-known.yml
- group: agent
  href: https://artifacts.apis.io/announcekit/llms/announcekit-llms.txt
  title: AnnounceKit llms.txt
  type: LLMsTxt
  url: llms/announcekit-llms.txt
- group: agent
  href: https://artifacts.apis.io/announcekit/skills/_index.yml
  title: AnnounceKit Agent Skills
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/announcekit/changelog/announcekit-changelog.yml
  title: AnnounceKit Changelog Artifact
  type: ChangeLog
  url: changelog/announcekit-changelog.yml
- group: design
  href: https://artifacts.apis.io/announcekit/components/announcekit-components.yml
  title: AnnounceKit Embeddable Components
  type: Components
  url: components/announcekit-components.yml
- group: commercial
  href: https://artifacts.apis.io/announcekit/plans/announcekit-plans-pricing.yml
  title: AnnounceKit Plans and Pricing
  type: Plans
  url: plans/announcekit-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/announcekit/security/announcekit-trust-center.yml
  title: AnnounceKit Compliance Program
  type: Compliance
  url: security/announcekit-trust-center.yml
- group: operate
  title: AnnounceKit Status Page
  type: StatusPage
  url: https://status.announcekit.app/
- group: operate
  title: AnnounceKit Help Center
  type: Support
  url: https://help.announcekit.app
- group: operate
  title: AnnounceKit Product Roadmap
  type: Roadmap
  url: https://announcekit.app/product-roadmap
- group: start
  title: AnnounceKit Sign Up
  type: SignUp
  url: https://announcekit.app/dashboard/register
- group: start
  title: AnnounceKit Log In
  type: Login
  url: https://announcekit.app/dashboard/login
- group: docs
  title: AnnounceKit MCP Server Documentation
  type: Documentation
  url: https://announcekit.app/docs/mcp
- group: commercial
  href: https://artifacts.apis.io/announcekit/terms/announcekit-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/announcekit-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/announcekit/privacy/announcekit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/announcekit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/announcekit/compliance/announcekit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/announcekit-compliance.yml
- group: other
  href: https://artifacts.apis.io/announcekit/eligibility/announcekit-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/announcekit-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/announcekit/data-license/announcekit-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/announcekit-data-license.yml
created: '2026-03-29'
description: AnnounceKit is a product communication platform providing changelog management, in-app notification widgets, feature request boards, roadmaps, and NPS surveys. It enables product teams to communicate updates to users via 10+ widget display modes, email digests, Slack, webhooks, and RSS, with GraphQL and REST APIs for programmatic integration.
finops:
- has_sources: true
  method: derived
  name: AnnounceKit Finops
  primary_unit: add-on
  service_category: ''
  slug: announcekit-finops
  template: false
graphqls:
- description: 'generated: ''2026-09-02'''
  name: AnnounceKit GraphQL API
  slug: announcekit-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/announcekit.png
layout: provider
mcp_servers:
- description: 'AnnounceKit publishes a first-party Model Context Protocol server that wraps its GraphQL API. It ships two ways from one codebase: a hosted Streamable-HTTP endpoint an agent can call today, and an npx'
  name: AnnounceKit MCP Server
  slug: announcekit-mcp-server
modified: '2026-09-02'
name: AnnounceKit
nav: Providers
network: true
overview: 'AnnounceKit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Changelog, Feature Requests, NPS, Notification, and Product Communication.


  The AnnounceKit catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  AnnounceKit''s developer surface includes documentation, pricing, changelog, code examples, engineering blog, support, signup flow, and 29 more developer resources.'
plans:
- name: AnnounceKit Plans Pricing
  plan_count: 17
  slug: announcekit-plans-pricing
- name: AnnounceKit Price Estimates
  plan_count: 0
  slug: announcekit-price-estimates
random_paper: 23
rate_limits:
- limit_count: 1
  name: AnnounceKit Rate Limits
  slug: announcekit-rate-limits
scopes:
- name: AnnounceKit Scopes
  scope_count: 2
  slug: announcekit-scopes
  summary_line: 2 scopes
score:
  band: strong
  composite: 62.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.95
      facet: regulatory
      mean: 15.1
      score: 34.8
      weight: 0.15
    base: 59.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.91
  coverage:
    artifact_dirs: 34
    catalog_earned: 60.0
    catalog_earned_first_party: 20.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 52.0
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 69.0
  previous_composite: 62.9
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
    score: 34.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/announcekit/announcekit-2026-06-20T172011.png
security:
- kind: authentication
  name: AnnounceKit Authentication
  slug: announcekit-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: AnnounceKit Domain Security
  slug: announcekit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: AnnounceKit Trust Center
  slug: announcekit-trust-center
  summary_line: SOC 2 Type II, GDPR
skill_count: 3
skills:
- name: announcekit-publish-release-note
  slug: announcekit-publish-release-note
  url: https://artifacts.apis.io/announcekit/skills/announcekit-publish-release-note.md
- name: announcekit-report-post-performance
  slug: announcekit-report-post-performance
  url: https://artifacts.apis.io/announcekit/skills/announcekit-report-post-performance.md
- name: announcekit-triage-feature-requests
  slug: announcekit-triage-feature-requests
  url: https://artifacts.apis.io/announcekit/skills/announcekit-triage-feature-requests.md
slug: announcekit
tags:
- Changelog
- Feature Requests
- NPS
- Notification
- Product Communication
- Roadmaps
- Software-as-a-Service
- Widgets
website: https://announcekit.app/
---
