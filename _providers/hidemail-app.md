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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 32
  human_in_the_loop: 4
  name: HideMail Agentic Access
  operation_count: 46
  slug: hidemail-app-agentic-access
  summary_line: 46 operations · 32 acting · 4 human-in-the-loop
api_count: 1
apis:
- baseURL: https://hidemail.app
  baseurl_source: declared
  description: The Endpoints API from HideMail — 19 operation(s) for endpoints.
  name: HideMail Endpoints API
  slug: hidemail-app-endpoints-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/hidemail-app/agentic-access/hidemail-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hidemail-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hidemail-app/plans/hidemail-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hidemail-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hidemail-app/rules/hidemail-app-rules.yml
  title: ''
  type: Spectral
  url: rules/hidemail-app-rules.yml
- group: design
  href: https://artifacts.apis.io/hidemail-app/vocabulary/hidemail-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hidemail-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hidemail-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/hidemail-app/changelog/hidemail-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/hidemail-app-changelog.yml
- group: design
  href: https://artifacts.apis.io/hidemail-app/errors/hidemail-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hidemail-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hidemail-app/conformance/hidemail-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hidemail-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hidemail-app/llms/hidemail-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hidemail-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/hidemail-app/well-known/hidemail-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hidemail-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/hidemail-app/hosts/hidemail-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hidemail-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/hidemail-app/vendors/hidemail-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hidemail-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/hidemail-app/packages/hidemail-app-packages.yml
  title: ''
  type: SDKs
  url: packages/hidemail-app-packages.yml
- group: build
  href: https://artifacts.apis.io/hidemail-app/packages/hidemail-app-packages.yml
  title: ''
  type: Packages
  url: packages/hidemail-app-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hidemail.app/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://hidemail.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hidemail.app/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://hidemail.app/pricing
- group: start
  title: ''
  type: Login
  url: https://hidemail.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://hidemail.app/docs/openapi.yaml
- group: operate
  title: ''
  type: ChangeLog
  url: https://hidemail.app/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://hidemail.app/docs/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/HideMail
- group: auth
  href: https://artifacts.apis.io/hidemail-app/authentication/hidemail-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hidemail-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hidemail-app/security/hidemail-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hidemail-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hidemail.app/
created: '2026-11-11'
description: HideMail provides a privacy‑focused email alias service that lets users generate random disposable email addresses which forward to their real inboxes, protecting against spam and unwanted tracking. The platform offers a web dashboard and browser extensions, supports multiple languages, and is free with optional paid features. It aims to keep personal communications secure while simplifying account sign‑ups.
image: https://hidemail.app/images/screen1.png
layout: provider
modified: '2026-11-11'
name: HideMail
nav: Providers
network: true
overview: 'HideMail publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Endpoints API. Tagged areas include Company, Email, Privacy, Alias, and Software-as-a-Service.


  The HideMail catalog on APIs.io includes 1 Spectral governance ruleset.


  HideMail''s developer surface includes changelog, support, pricing, documentation, API reference, authentication, and 20 more developer resources.'
plans:
- name: HideMail Plans Pricing
  plan_count: 1
  slug: hidemail-app-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: HideMail API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 2
  slug: hidemail-app-rules
score:
  band: developing
  composite: 45.2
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
    base: 45.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.22
  coverage:
    artifact_dirs: 22
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 51.3
    developer_ergonomics: 41.3
    discoverability: 83.9
    operational_transparency: 19.0
  previous_composite: 45.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
screenshot: https://apis.io/screenshots/hidemail-app/hidemail-app-2026-12-08T214605.png
security:
- kind: authentication
  name: HideMail Authentication
  slug: hidemail-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: HideMail Domain Security
  slug: hidemail-app-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: hidemail-app-create-token-and-get-user
  slug: hidemail-app-create-token-and-get-user
  url: https://artifacts.apis.io/hidemail-app/skills/hidemail-app-create-token-and-get-user.md
slug: hidemail-app
tags:
- Company
- Email
- Privacy
- Alias
- Software-as-a-Service
- Free
website: https://hidemail.app/
---
