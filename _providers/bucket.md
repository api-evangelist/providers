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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 48.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Bucket Agentic Access
  operation_count: 16
  slug: bucket-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- description: JSON-over-HTTP API browsers and backends use at runtime to fetch evaluated and enabled flags, and to send users, companies and feature-usage events. Publishable-key (client) or secret-key (server) bea
  name: Reflag Runtime API
  slug: reflag-runtime-api
- baseURL: https://app.reflag.com/api
  baseurl_source: declared
  description: The Apps API from Bucket — 9 operation(s) for apps.
  name: Bucket Apps API
  phrasing_intents:
  - id: getApp
    intent: Get an application
    question: What details are stored for one application?
  - id: listApps
    intent: List applications
    question: Which applications do I have access to?
  - id: listEnvironments
    intent: List an application's environments
    question: What environments does an application have?
  - id: getEnvironment
    intent: Get an environment
    question: What are the details of one environment?
  - id: listFlags
    intent: List an application's flags
    question: Which feature flags exist in an application?
  - id: createFlag
    intent: Create a feature flag
    question: How do I add a new feature flag to an app?
  - id: updateFlag
    intent: Update a feature flag
    question: Can I rename or archive an existing flag?
  - id: getFlagTargeting
    intent: Get a flag's targeting in an environment
    question: Which users and companies see a flag in a given environment?
  phrasing_ops: 16
  slug: bucket-apps-api
artifact_total: 14
collections:
- collection_type: open
  name: Reflag Management Apps API
  slug: open-bucket-apps-api
common:
- group: commercial
  href: https://artifacts.apis.io/bucket/plans/bucket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bucket-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/bucket/capabilities/bucket-capability-edges.yml
  title: Bucket Business Capability Map
  type: CapabilityMap
  url: capabilities/bucket-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/bucket/overlays/bucket-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/bucket-management-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/bucket/security/bucket-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bucket-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://reflag.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.reflag.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.reflag.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.reflag.com/api/reflag-rest-api/reflag-api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.reflag.com/welcome/readme
- group: company
  title: ''
  type: Blog
  url: https://reflag.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://reflag.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://reflag.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.reflag.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.reflag.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://reflag.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://reflag.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/reflagcom
- group: operate
  title: ''
  type: StatusPage
  url: https://status.reflag.com
- group: auth
  title: ''
  type: Security
  url: https://reflag.com/legal/security-policy
- group: auth
  title: ''
  type: Compliance
  url: https://reflag.com/security
- group: build
  href: https://artifacts.apis.io/bucket/packages/bucket-packages.yml
  title: ''
  type: Packages
  url: packages/bucket-packages.yml
- group: build
  href: https://artifacts.apis.io/bucket/packages/bucket-packages.yml
  title: ''
  type: SDKs
  url: packages/bucket-packages.yml
- group: build
  href: https://artifacts.apis.io/bucket/cli/bucket-cli.yml
  title: ''
  type: CLI
  url: cli/bucket-cli.yml
- group: agent
  href: https://artifacts.apis.io/bucket/mcp/bucket-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/bucket-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bucket/llms/bucket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bucket-llms.txt
- group: agent
  href: https://artifacts.apis.io/bucket/well-known/bucket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bucket-well-known.yml
- group: auth
  href: https://artifacts.apis.io/bucket/authentication/bucket-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bucket-authentication.yml
- group: design
  href: https://artifacts.apis.io/bucket/conventions/bucket-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bucket-conventions.yml
- group: design
  href: https://artifacts.apis.io/bucket/conformance/bucket-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bucket-conformance.yml
- group: design
  href: https://artifacts.apis.io/bucket/lifecycle/bucket-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bucket-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bucket/components/bucket-components.yml
  title: ''
  type: Components
  url: components/bucket-components.yml
- group: auth
  href: https://artifacts.apis.io/bucket/security/bucket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bucket-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bucket/security/bucket-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bucket-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/bucket/agentic-access/bucket-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bucket-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/bucket/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/bucket/terms/bucket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bucket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bucket/privacy/bucket-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bucket-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bucket/eligibility/bucket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bucket-eligibility.yml
created: '2026-07-17'
description: Bucket (rebranded to Reflag in 2026, reflag.com) is a TypeScript-first feature management platform built for B2B SaaS teams. It provides feature flags with self-cleaning lifecycle automation, AI/agent integration via a hosted MCP server, strongly typed SDKs for React, React Native, Vue, Next.js, Node.js and the browser, OpenFeature providers, local flag evaluation for zero-latency and downtime protection, feature entitlements, in-app feedback collection, and deep integrations with Linear, Slack, GitHub, Datadog, Vercel and analytics tools. The platform exposes two APIs — a Runtime API for evaluating flags for users and companies at request time, and a Management API for programmatically managing apps, environments, flags and targeting rules from CI/CD. Backed by 500 Global and Creandum.
finops:
- has_sources: true
  method: derived
  name: Bucket Finops
  primary_unit: subscription
  service_category: ''
  slug: bucket-finops
  template: false
image: https://cdn.prod.website-files.com/68a872edf3df6064de547670/68b8414134c540f12c2928bc_reflag-dynamic-favicon.svg
layout: provider
modified: '2026-07-18'
name: Bucket
nav: Providers
network: true
overview: 'Bucket publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Apps API, and 1 more. Tagged areas include Company, Feature Flags, Feature Management, Feature Flagging, and Developer Tools.


  The Bucket catalog on APIs.io includes 1 Spectral governance ruleset.


  Bucket''s developer surface includes documentation, API reference, getting-started guide, engineering blog, changelog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Bucket Plans Pricing
  plan_count: 3
  slug: bucket-plans-pricing
- name: Bucket Price Estimates
  plan_count: 0
  slug: bucket-price-estimates
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Bucket API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 1
    warn: 6
  slug: bucket-rules
score:
  band: strong
  composite: 66.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 61.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.49
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 63.7
    developer_ergonomics: 69.2
    discoverability: 75.0
    operational_transparency: 35.7
  previous_composite: 66.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 1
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
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/bucket/bucket-2026-07-25T204024.png
security:
- kind: authentication
  name: Bucket Authentication
  slug: bucket-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Bucket Domain Security
  slug: bucket-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Bucket Vulnerability Disclosure
  slug: bucket-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Bucket Trust Center
  slug: bucket-trust-center
  summary_line: SOC 2, GDPR
skill_count: 2
skills:
- name: Create and configure a feature flag
  slug: bucket-create-and-configure-flag
  url: https://artifacts.apis.io/bucket/skills/bucket-create-and-configure-flag.md
- name: Target a flag to a company or user
  slug: bucket-target-company-and-user
  url: https://artifacts.apis.io/bucket/skills/bucket-target-company-and-user.md
slug: bucket
tags:
- Company
- Feature Flags
- Feature Management
- Feature Flagging
- Developer Tools
- Software-as-a-Service
- Entitlements
- Experimentation
- MCP
website: https://reflag.com
---
