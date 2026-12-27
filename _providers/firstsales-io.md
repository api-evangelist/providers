---
access_model:
  confidence: high
  label: Paid · Requires approval
  onboarding: approval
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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: FirstSales Agentic Access
  operation_count: 20
  slug: firstsales-io-agentic-access
  summary_line: 20 operations · 11 acting
api_count: 1
apis:
- baseURL: https://firstsales.io
  baseurl_source: declared
  description: AI-assisted cold-email content analysis.
  name: FirstSales Analyze API
  slug: firstsales-io-analyze-api
- baseURL: https://firstsales.io
  baseurl_source: declared
  description: DNS record and deliverability diagnostics.
  name: FirstSales DNS API
  slug: firstsales-io-dns-api
- baseURL: https://firstsales.io
  baseurl_source: declared
  description: Domain intelligence (age, records, subdomains).
  name: FirstSales Domain API
  slug: firstsales-io-domain-api
- baseURL: https://firstsales.io
  baseurl_source: declared
  description: Email address validation and risk checks.
  name: FirstSales Email API
  slug: firstsales-io-email-api
- baseURL: https://firstsales.io
  baseurl_source: declared
  description: Temporary test inbox and received-email analysis.
  name: FirstSales Mail Tester API
  slug: firstsales-io-mail-tester-api
- baseURL: https://firstsales.io
  baseurl_source: declared
  description: Service health.
  name: FirstSales System API
  slug: firstsales-io-system-api
- baseURL: https://firstsales.io
  baseurl_source: declared
  description: Public, no-auth tutorial content feed.
  name: FirstSales Tutorials API
  slug: firstsales-io-tutorials-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/firstsales-io/capabilities/firstsales-io-capability-edges.yml
  title: FirstSales Business Capability Map
  type: CapabilityMap
  url: capabilities/firstsales-io-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/firstsales-io/agentic-access/firstsales-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/firstsales-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/firstsales-io/rate-limits/firstsales-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/firstsales-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/firstsales-io/plans/firstsales-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/firstsales-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/firstsales-io/rules/firstsales-io-rules.yml
  title: ''
  type: Spectral
  url: rules/firstsales-io-rules.yml
- group: design
  href: https://artifacts.apis.io/firstsales-io/json-ld/firstsales-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/firstsales-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/firstsales-io/vocabulary/firstsales-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/firstsales-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/firstsales-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/firstsales-io/data-model/firstsales-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/firstsales-io-data-model.yml
- group: build
  href: https://artifacts.apis.io/firstsales-io/cli/firstsales-io-cli.yml
  title: ''
  type: CLI
  url: cli/firstsales-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/firstsales-io/changelog/firstsales-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/firstsales-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/firstsales-io/conventions/firstsales-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/firstsales-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/firstsales-io/conventions/firstsales-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/firstsales-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/firstsales-io/authentication/firstsales-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/firstsales-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/firstsales-io/errors/firstsales-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/firstsales-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/firstsales-io/conformance/firstsales-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/firstsales-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/firstsales-io/llms/firstsales-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/firstsales-io-llms.txt
- group: other
  href: https://artifacts.apis.io/firstsales-io/a2a/firstsales-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/firstsales-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/firstsales-io/well-known/firstsales-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/firstsales-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/firstsales-io/hosts/firstsales-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/firstsales-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/firstsales-io/vendors/firstsales-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/firstsales-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.firstsales.io/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developer.firstsales.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.firstsales.io\
- group: auth
  href: https://artifacts.apis.io/firstsales-io/security/firstsales-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/firstsales-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://firstsales.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.firstsales.io/api-reference/introduction
- group: company
  title: ''
  type: Blog
  url: https://firstsales.io/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://firstsales.io/changelog/
- group: commercial
  title: ''
  type: Pricing
  url: https://firstsales.io/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://firstsales.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://firstsales.io/terms-of-service/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://firstsales.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.firstsales.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developer.firstsales.io/.well-known/skills/index.json
created: '2026-11-08'
description: FirstSales provides an AI‑powered cold email platform that lets users send unlimited cold emails from multiple mailboxes. The service includes AI agents that can find leads, draft personalized messages, and handle follow‑ups, as well as a warm‑up feature to improve deliverability. Pricing starts at $29 per month, and the platform integrates with popular CRMs and email providers. It aims to help sales teams scale outreach efficiently while maintaining compliance and deliverability best practices.
image: https://firstsales.io/og/?title=Your+AI+SDR+Books+Meetings+on+Autopilot+%7C+FirstSales&eyebrow=AI+SDR+PLATFORM&l=en&v=1&p=home&s=OfyenVW_d_c-OYMbQRFayawQgXZppN57s86aS0ALBIo
json_schemas:
- name: ColdEmailAnalysisResult
  property_count: 8
  slug: firstsales-io-cold-email-analysis-result
- name: DisposableCheckResult
  property_count: 4
  slug: firstsales-io-disposable-check-result
- name: DkimResult
  property_count: 9
  slug: firstsales-io-dkim-result
- name: DomainAgeResult
  property_count: 10
  slug: firstsales-io-domain-age-result
- name: HealthResponse
  property_count: 3
  slug: firstsales-io-health-response
- name: PersonalizationAnalysisResult
  property_count: 6
  slug: firstsales-io-personalization-analysis-result
- name: PublicTutorial
  property_count: 10
  slug: firstsales-io-public-tutorial
jsonld:
- class_count: 20
  name: Firstsales Io Context
  property_count: 78
  slug: firstsales-io-context
layout: provider
modified: '2026-11-08'
name: FirstSales
nav: Providers
network: true
overview: 'FirstSales publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Analyze API, DNS API, Domain API, and 4 more. Tagged areas include AI outbound sales, Cold Email, Email Warm-up, and Lead Generation.


  The FirstSales catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FirstSales'' developer surface includes CLI, changelog, authentication, getting-started guide, documentation, API reference, engineering blog, and 28 more developer resources.'
plans:
- name: FirstSales Plans Pricing
  plan_count: 21
  slug: firstsales-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: FirstSales Rate Limits
  slug: firstsales-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: FirstSales API Rules
  rule_count: 68
  severity_counts:
    error: 61
    hint: 0
    info: 1
    warn: 6
  slug: firstsales-io-rules
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.61
  coverage:
    artifact_dirs: 29
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.6
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: FirstSales Authentication
  slug: firstsales-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FirstSales Domain Security
  slug: firstsales-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: analyze-cold-email
  slug: firstsales-io-analyze-cold-email
  url: https://artifacts.apis.io/firstsales-io/skills/firstsales-io-analyze-cold-email.md
slug: firstsales-io
tags:
- AI outbound sales
- Cold Email
- Email Warm-up
- Lead Generation
website: https://firstsales.io/
---
