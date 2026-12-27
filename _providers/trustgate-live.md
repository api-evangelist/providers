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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 4
  name: Trustgate Agentic Access
  operation_count: 57
  slug: trustgate-live-agentic-access
  summary_line: 57 operations · 33 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://trustgate.live
  baseurl_source: declared
  description: Async bulk checking of lists and files.
  name: Trustgate Bulk jobs API
  slug: trustgate-live-bulk-jobs-api
- baseURL: https://trustgate.live
  baseurl_source: declared
  description: IP / proxy, email, phone and domain scoring, plus the single-item check with full details.
  name: Trustgate Checks API
  slug: trustgate-live-checks-api
- baseURL: https://trustgate.live
  baseurl_source: declared
  description: 'Browser device intelligence: verify a collected token, read devices.'
  name: Trustgate Devices API
  slug: trustgate-live-devices-api
- baseURL: https://trustgate.live
  baseurl_source: declared
  description: Your fraud / legit labels on past checks.
  name: Trustgate Feedback API
  slug: trustgate-live-feedback-api
- baseURL: https://trustgate.live
  baseurl_source: declared
  description: The org-scoped graph of records that showed up together.
  name: Trustgate Links API
  slug: trustgate-live-links-api
- baseURL: https://trustgate.live
  baseurl_source: declared
  description: Custom scoring rules, allow / block lists and per-key risk-tier thresholds.
  name: Trustgate Rules and lists API
  slug: trustgate-live-rules-and-lists-api
- baseURL: https://trustgate.live
  baseurl_source: declared
  description: Per-org learning from your own feedback.
  name: Trustgate Tuning API
  slug: trustgate-live-tuning-api
- baseURL: https://trustgate.live
  baseurl_source: declared
  description: Scheduled re-checks of hot records with change alerts.
  name: Trustgate Watchlist API
  slug: trustgate-live-watchlist-api
artifact_total: 24
common:
- group: auth
  href: https://artifacts.apis.io/trustgate-live/well-known/trustgate-live-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/trustgate-live-security.txt
- group: agent
  href: https://artifacts.apis.io/trustgate-live/well-known/trustgate-live-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustgate-live-well-known.yml
- group: agent
  href: https://artifacts.apis.io/trustgate-live/agentic-access/trustgate-live-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trustgate-live-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trustgate-live/plans/trustgate-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trustgate-live-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trustgate-live/rules/trustgate-live-rules.yml
  title: ''
  type: Spectral
  url: rules/trustgate-live-rules.yml
- group: design
  href: https://artifacts.apis.io/trustgate-live/json-ld/trustgate-live-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trustgate-live-context.jsonld
- group: design
  href: https://artifacts.apis.io/trustgate-live/vocabulary/trustgate-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trustgate-live-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trustgate-live/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trustgate-live/data-model/trustgate-live-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trustgate-live-data-model.yml
- group: operate
  href: https://artifacts.apis.io/trustgate-live/changelog/trustgate-live-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/trustgate-live-changelog.yml
- group: design
  href: https://artifacts.apis.io/trustgate-live/conventions/trustgate-live-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/trustgate-live-conventions.yml
- group: design
  href: https://artifacts.apis.io/trustgate-live/conventions/trustgate-live-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trustgate-live-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trustgate-live/authentication/trustgate-live-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trustgate-live-authentication.yml
- group: design
  href: https://artifacts.apis.io/trustgate-live/errors/trustgate-live-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trustgate-live-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trustgate-live/conformance/trustgate-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trustgate-live-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trustgate-live/llms/trustgate-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustgate-live-llms.txt
- group: other
  href: https://artifacts.apis.io/trustgate-live/hosts/trustgate-live-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustgate-live-hosts.yml
- group: build
  href: https://artifacts.apis.io/trustgate-live/packages/trustgate-live-packages.yml
  title: ''
  type: SDKs
  url: packages/trustgate-live-packages.yml
- group: build
  href: https://artifacts.apis.io/trustgate-live/packages/trustgate-live-packages.yml
  title: ''
  type: Packages
  url: packages/trustgate-live-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustgate.live/terms
- group: operate
  title: ''
  type: Support
  url: https://trustgate.live/help
- group: start
  title: ''
  type: SignUp
  url: https://trustgate.live/app/register
- group: auth
  title: ''
  type: Security
  url: https://trustgate.live/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustgate.live/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://trustgate.live/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://trustgate.live/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://trustgate.live/proxy-vpn-detection-api
- group: auth
  href: https://artifacts.apis.io/trustgate-live/security/trustgate-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustgate-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustgate.live
- group: docs
  title: ''
  type: Documentation
  url: https://trustgate.live/docs
created: '2026-12-12'
description: Trustgate provides a fraud‑prevention API that scores IP addresses, email addresses, phone numbers, domains and browser devices. It detects proxies, VPNs, Tor nodes, datacenter IPs, disposable emails, invalid phones, malicious domains and bots. Each check returns a 0‑100 fraud score with evidence. Plans range from a free tier with limited credits to paid plans offering thousands of daily checks. The service is API‑first, with REST endpoints and SDKs for multiple languages.
image: https://trustgate.live/site/static/og-home.png?v=2
json_schemas:
- name: DeviceVerifyResponse
  property_count: 15
  slug: trustgate-live-device-verify-response
- name: DomainCheck
  property_count: 32
  slug: trustgate-live-domain-check
- name: EmailCheck
  property_count: 49
  slug: trustgate-live-email-check
- name: IpCheck
  property_count: 41
  slug: trustgate-live-ip-check
- name: PhoneCheck
  property_count: 39
  slug: trustgate-live-phone-check
- name: WatchDetailResponse
  property_count: 3
  slug: trustgate-live-watch-detail-response
jsonld:
- class_count: 56
  name: Trustgate Live Context
  property_count: 216
  slug: trustgate-live-context
layout: provider
modified: '2026-12-12'
name: Trustgate
nav: Providers
network: true
overview: 'Trustgate publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Bulk jobs API, Checks API, Devices API, and 5 more. Tagged areas include Company, Fraud Prevention, Scoring, and Security.


  The Trustgate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trustgate''s developer surface includes changelog, authentication, support, signup flow, pricing, getting-started guide, documentation, and 23 more developer resources.'
plans:
- name: Trustgate Plans Pricing
  plan_count: 4
  slug: trustgate-live-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Trustgate API Rules
  rule_count: 66
  severity_counts:
    error: 56
    hint: 0
    info: 2
    warn: 8
  slug: trustgate-live-rules
score:
  band: strong
  composite: 54.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.45
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 45.9
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trustgate Authentication
  slug: trustgate-live-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Trustgate Domain Security
  slug: trustgate-live-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: trustgate-live-bulk-job-run
  slug: trustgate-live-bulk-job-run
  url: https://artifacts.apis.io/trustgate-live/skills/trustgate-live-bulk-job-run.md
- name: trustgate-live-create-and-test-rule
  slug: trustgate-live-create-and-test-rule
  url: https://artifacts.apis.io/trustgate-live/skills/trustgate-live-create-and-test-rule.md
- name: trustgate-live-feedback-management
  slug: trustgate-live-feedback-management
  url: https://artifacts.apis.io/trustgate-live/skills/trustgate-live-feedback-management.md
- name: trustgate-live-verify-and-get-device
  slug: trustgate-live-verify-and-get-device
  url: https://artifacts.apis.io/trustgate-live/skills/trustgate-live-verify-and-get-device.md
slug: trustgate-live
tags:
- Company
- Fraud Prevention
- Scoring
- Security
website: https://trustgate.live
---
