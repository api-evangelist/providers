---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.guide.co
  baseurl_source: declared
  description: Read-only REST API, authenticated with an account-scoped Guide API key sent in an `api_key` header, that lets other tools look up the people (email, time zone, working hours, interview limits) and int
  name: Guide External API
  slug: guide-external-api
artifact_total: 9
common:
- group: commercial
  href: https://artifacts.apis.io/guide-co/plans/guide-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guide-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/guide-co/rules/guide-co-rules.yml
  title: ''
  type: Spectral
  url: rules/guide-co-rules.yml
- group: design
  href: https://artifacts.apis.io/guide-co/vocabulary/guide-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/guide-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/guide-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/guide-co/conventions/guide-co-conventions.yml
  title: ''
  type: Conventions
  url: conventions/guide-co-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.guide.co/
- group: auth
  href: https://artifacts.apis.io/guide-co/authentication/guide-co-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guide-co-authentication.yml
- group: operate
  href: https://artifacts.apis.io/guide-co/lifecycle/guide-co-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/guide-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/guide-co/lifecycle/guide-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/guide-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/guide-co/errors/guide-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/guide-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/guide-co/conformance/guide-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guide-co-conformance.yml
- group: other
  href: https://artifacts.apis.io/guide-co/overlays/guide-co-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/guide-co-external-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/guide-co/llms/guide-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/guide-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/guide-co/well-known/guide-co-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/guide-co-support-security.txt
- group: agent
  href: https://artifacts.apis.io/guide-co/well-known/guide-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guide-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/guide-co/hosts/guide-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guide-co-hosts.yml
- group: build
  href: https://artifacts.apis.io/guide-co/integrations/guide-co-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/guide-co-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/guide-co/vendors/guide-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guide-co-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.guide.co/
- group: auth
  href: https://artifacts.apis.io/guide-co/security/guide-co-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/guide-co-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/guide-co/security/guide-co-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guide-co-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guide-co/security/guide-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guide-co-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://www.guide.co/security
- group: company
  title: ''
  type: Blog
  url: https://www.guide.co/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.guide.co/blog-topics/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.guide.co/pricing-3
- group: operate
  title: ''
  type: Support
  url: https://support.guide.co/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.guide.co/
- group: start
  title: ''
  type: Login
  url: https://app3.guide.co/login
- group: company
  title: ''
  type: Careers
  url: https://guide.co/careers
- group: company
  title: ''
  type: About
  url: https://www.guide.co/company
- group: operate
  title: ''
  type: ContactSales
  url: https://www.guide.co/contact-sales
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.guide.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.guide.co/privacy
created: '2026-12-16'
description: Guide (operated by IDK Labs, Inc.) is a recruiting operations platform that uses AI to schedule interviews with human-level candidate experience and accuracy. Its products include an AI scheduler, a branded candidate portal, candidate messaging and surveys, and it integrates with applicant tracking systems so recruiters keep control and visibility of every interviewer interaction from their existing workflow. Guide is backed by First Round Capital. Its help center documents a small read-only external API (people and interviewer pools, API-key auth) at app.guide.co/api/external; no OpenAPI or other machine-readable contract is published.
image: https://cdn.prod.website-files.com/63d2a8083901610270ff19e1/67db733ce31508fc0c506cc8_66bae6182f951e107f49e9e6e3665bb1_og-image%20%281%29.jpg
layout: provider
modified: '2026-12-17'
name: Guide
nav: Providers
network: true
overview: 'Guide is listed with 1 API on the [APIs.io](https://apis.io/) network: External API. Tagged areas include Company, Recruiting, Interview Scheduling, Artificial Intelligence, and Human Resources.


  The Guide catalog on APIs.io includes 1 Spectral governance ruleset.


  Guide''s developer surface includes authentication, engineering blog, pricing, support, and 30 more developer resources.'
plans:
- name: Guide Plans Pricing
  plan_count: 3
  slug: guide-co-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Guide Rate Limits
  slug: guide-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: Guide API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: guide-co-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.02
      facet: regulatory
      mean: 18.8
      score: 32.3
      weight: 0.15
    base: 40.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.86
  coverage:
    artifact_dirs: 22
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -11.5
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 36.6
    discoverability: 85.7
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 32.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Guide Authentication
  slug: guide-co-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Guide Domain Security
  slug: guide-co-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Guide Vulnerability Disclosure
  slug: guide-co-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Guide Trust Center
  slug: guide-co-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: guide-co-export-interviewer-availability
  slug: guide-co-export-interviewer-availability
  url: https://artifacts.apis.io/guide-co/skills/guide-co-export-interviewer-availability.md
slug: guide-co
tags:
- Company
- Recruiting
- Interview Scheduling
- Artificial Intelligence
- Human Resources
- Candidate Experience
- Talent Acquisition
website: https://www.guide.co/
---
